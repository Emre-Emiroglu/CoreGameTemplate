using System;
using System.Collections.Generic;
using CoreGameTemplate.Runtime.Data.ScriptableObjects.CrossScene;
using CoreGameTemplate.Runtime.Data.ValueObjects.CrossScene;
using CoreGameTemplate.Runtime.Enums.CrossScene;
using ModelViewMediatorController.Runtime;
using PersistentData.Runtime;

namespace CoreGameTemplate.Runtime.Models.CrossScene
{
    public sealed class CurrencyModel : Model<CurrencySettings>
    {
        #region Fields
        private CurrencyPersistentData _currencyPersistentData;
        #endregion

        #region Getters
        public CurrencyPersistentData CurrencyPersistentData => _currencyPersistentData;
        #endregion

        #region Constructor
        public CurrencyModel(CurrencySettings settings) : base(settings)
        {
            _currencyPersistentData =
                new CurrencyPersistentData(new Dictionary<CurrencyTypes, int>(settings.DefaultCurrencyValues));

            try
            {
                LoadData();

                if (AddMissingCurrencies())
                    SaveData();
            }
            catch (Exception)
            {
                _currencyPersistentData =
                    new CurrencyPersistentData(new Dictionary<CurrencyTypes, int>(settings.DefaultCurrencyValues));

                SaveData();
            }
        }
        #endregion

        #region Executes
        public void ChangeCurrencyValue(CurrencyTypes currencyType, int amount, bool isSet)
        {
            Dictionary<CurrencyTypes, int> currencyValues = _currencyPersistentData.CurrencyValues;

            currencyValues.TryGetValue(currencyType, out int lastValue);

            currencyValues[currencyType] = isSet ? amount : lastValue + amount;

            SaveData();
        }
        public override void LoadData() => _currencyPersistentData =
            PersistentDataServiceUtilities.Load<CurrencyPersistentData>(nameof(_currencyPersistentData));
        public override void SaveData() =>
            PersistentDataServiceUtilities.Save(nameof(_currencyPersistentData), _currencyPersistentData);
        /// <summary>
        /// Adds currency types that exist in <see cref="CurrencySettings"/> but not in an older save file
        /// (e.g. after a new <see cref="CurrencyTypes"/> value was added). Returns true if anything was added.
        /// </summary>
        private bool AddMissingCurrencies()
        {
            Dictionary<CurrencyTypes, int> currencyValues = _currencyPersistentData.CurrencyValues;

            if (currencyValues == null)
                throw new InvalidOperationException("Saved currency data has no values.");

            bool isChanged = false;

            foreach (KeyValuePair<CurrencyTypes, int> defaultValue in Settings.DefaultCurrencyValues)
                isChanged |= currencyValues.TryAdd(defaultValue.Key, defaultValue.Value);

            return isChanged;
        }
        #endregion
    }
}