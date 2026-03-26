def _get_trace_config(hass: HomeAssistant, trace_config: dict[str, Any]) -> dict[str, Any]:
    """Get trace config with global default applied."""
    from homeassistant.components.trace import CONF_STORED_TRACES, DATA_TRACE_CONFIG, DEFAULT_STORED_TRACES
    
    # If stored_traces not specified in automation trace config, use global config
    if CONF_STORED_TRACES not in trace_config:
        global_default = hass.data.get(DATA_TRACE_CONFIG, DEFAULT_STORED_TRACES)
        trace_config = {**trace_config, CONF_STORED_TRACES: global_default}
    
    return trace_config
