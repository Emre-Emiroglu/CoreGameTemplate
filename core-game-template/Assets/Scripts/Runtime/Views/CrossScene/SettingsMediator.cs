using System;
using System.Collections.Generic;
using CoreGameTemplate.Runtime.Controllers.CrossScene;
using CoreGameTemplate.Runtime.Data.ScriptableObjects.CrossScene;
using CoreGameTemplate.Runtime.Enums.CrossScene;
using CoreGameTemplate.Runtime.Models.CrossScene;
using CoreGameTemplate.Runtime.Signals.CrossScene;
using ModelViewMediatorController.Runtime;
using UnityEngine.Events;
using UnityEngine.UI;
using VContainer.Unity;

namespace CoreGameTemplate.Runtime.Views.CrossScene
{
    public sealed class SettingsMediator : Mediator<SettingsModel, Settings, SettingsView>, IInitializable, IDisposable
    {
        #region ReadonlyFields
        private readonly SignalBus.Runtime.SignalBus _signalBus;
        private readonly SettingsVerticalGroupController _settingsVerticalGroupController;
        private readonly SettingsButtonVisualController _settingsButtonVisualController;
        private readonly SettingsButtonController _settingsButtonController;
        private readonly MainButtonController _mainButtonController;
        private readonly ExitButtonController _exitButtonController;
        private readonly Dictionary<SettingsTypes, UnityAction> _settingsButtonListeners = new();
        #endregion
        
        #region Constructor
        public SettingsMediator(SettingsModel model, SettingsView view, SignalBus.Runtime.SignalBus signalBus,
            SettingsVerticalGroupController settingsVerticalGroupController,
            SettingsButtonVisualController settingsButtonVisualController,
            SettingsButtonController settingsButtonController,
            MainButtonController mainButtonController,
            ExitButtonController exitButtonController) : base(model, view)
        {
            _signalBus = signalBus;
            _settingsVerticalGroupController = settingsVerticalGroupController;
            _settingsButtonVisualController = settingsButtonVisualController;
            _settingsButtonController = settingsButtonController;
            _mainButtonController = mainButtonController;
            _exitButtonController = exitButtonController;
        }
        #endregion

        #region Core
        public override void Initialize()
        {
            base.Initialize();
            
            _settingsVerticalGroupController.Execute(false);
        }
        public override void SetSubscriptions(bool isSubscribed)
        {
            if (isSubscribed)
            {
                _signalBus.Subscribe<ChangeUIPanelSignal>(OnChangeUIPanelSignal);
                
                View.Button.onClick.AddListener(OnMainButtonClicked);
                View.ExitButton.onClick.AddListener(OnExitButtonClicked);

                foreach (KeyValuePair<SettingsTypes, Button> item in View.SettingsButtons)
                {
                    _settingsButtonVisualController.Execute(item.Key);

                    SettingsTypes settingsType = item.Key;
                    UnityAction listener = () => OnSettingsButtonClicked(settingsType);

                    _settingsButtonListeners[settingsType] = listener;
                    item.Value.onClick.AddListener(listener);
                }
            }
            else
            {
                _signalBus.Unsubscribe<ChangeUIPanelSignal>(OnChangeUIPanelSignal);
                
                View.Button.onClick.RemoveListener(OnMainButtonClicked);
                View.ExitButton.onClick.RemoveListener(OnExitButtonClicked);

                foreach (KeyValuePair<SettingsTypes, Button> item in View.SettingsButtons)
                    if (_settingsButtonListeners.Remove(item.Key, out UnityAction listener))
                        item.Value.onClick.RemoveListener(listener);
            }
        }
        #endregion

        #region SignalReceivers
        private void OnChangeUIPanelSignal(ChangeUIPanelSignal signal)
        {
            _settingsVerticalGroupController.Execute(false);
            
            foreach (KeyValuePair<SettingsTypes, Button> item in View.SettingsButtons)
                _settingsButtonVisualController.Execute(item.Key);
        }
        #endregion

        #region ButtonReceivers
        private void OnMainButtonClicked() => _mainButtonController.Execute();
        private void OnExitButtonClicked() => _exitButtonController.Execute();
        private void OnSettingsButtonClicked(SettingsTypes settingsType) =>
            _settingsButtonController.Execute(settingsType);
        #endregion
    }
}