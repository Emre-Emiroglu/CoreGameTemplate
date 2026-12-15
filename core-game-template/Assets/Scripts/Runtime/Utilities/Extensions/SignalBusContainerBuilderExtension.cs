using UnityEngine;
using VContainer;

namespace CoreGameTemplate.Runtime.Utilities.Extensions
{
    /// <summary>
    /// Registers the application-wide <see cref="SignalBus.Runtime.SignalBus"/> in VContainer and declares signals
    /// from any <c>LifetimeScope.Configure</c>.
    /// </summary>
    /// <remarks>
    /// The bus is cached in a static field. The project has Domain Reload disabled (Enter Play Mode Options), so the
    /// cache is cleared before every play session and whenever <see cref="RegisterSignalBus"/> runs; otherwise the
    /// second Play would declare signals on the previous session's bus.
    /// </remarks>
    public static class SignalBusContainerBuilderExtension
    {
        #region Fields
        private static SignalBus.Runtime.SignalBus _signalBus;
        #endregion

        #region Core
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        private static void ResetStaticState() => _signalBus = null;
        #endregion

        #region Executes
        /// <summary>
        /// Declares <typeparamref name="TSignal"/> on the signal bus (once). Call it in the scope that owns the signal.
        /// </summary>
        public static void DeclareSignal<TSignal>(this IContainerBuilder containerBuilder)
        {
            if (_signalBus != null)
                DeclareLogic<TSignal>();
            else
            {
                containerBuilder.RegisterBuildCallback(container =>
                {
                    _signalBus = container.Resolve<SignalBus.Runtime.SignalBus>();

                    DeclareLogic<TSignal>();
                });
            }
        }
        /// <summary>
        /// Registers the signal bus as a singleton. Call it once, in the root (application) scope, before any
        /// <see cref="DeclareSignal{TSignal}"/>.
        /// </summary>
        public static void RegisterSignalBus(this IContainerBuilder containerBuilder)
        {
            _signalBus = null;

            containerBuilder.Register<SignalBus.Runtime.SignalBus>(Lifetime.Singleton).AsSelf();

            containerBuilder.RegisterBuildCallback(container =>
                _signalBus = container.Resolve<SignalBus.Runtime.SignalBus>());
        }
        private static void DeclareLogic<TSignal>()
        {
            if (!_signalBus.HasDeclared<TSignal>())
                _signalBus.DeclareSignal<TSignal>();
        }
        #endregion
    }
}