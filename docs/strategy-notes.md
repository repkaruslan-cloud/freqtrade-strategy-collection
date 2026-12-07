# Strategy notes



## ElliotV8_original_ichiv3MPreal

- **Class:** `ElliotV8_original_ichiv3MPreal`
- **Source timeframe:** `5m`; `inf_1h` is set to `1h` in the source.
- **Indicators:** EMA-based EWO (the class calls the helper with EMA lengths 50 and 200), RSI(14), fast RSI(4), slow RSI(20), HMA(50), SMA(9), and configurable EMA buy/sell bands.
- **Entry:** two long-entry alternatives require fast RSI below 35, price below the configured buy EMA offset, positive volume, and price below the configured sell EMA band; the alternatives distinguish EWO above the high threshold versus below the low threshold. One branch also applies the general RSI threshold.
- **Exit:** the source combines HMA/SMA/EMA, RSI and volume conditions in a single expression. Preserve and inspect the original expression when reviewing exact boolean precedence.
- **Risk settings in source:** stoploss `-0.20`; trailing stop enabled (`trailing_stop_positive=0.001`, offset `0.02`); profit-only exit signaling enabled; custom leverage returns the lower of 2.0 and the exchange-provided maximum.


## NotAnotherSMAOffsetStrategyMPreal

- **Class:** `NotAnotherSMAOffsetStrategyMPreal`
- **Source timeframe:** `5m`; `inf_1h` is set to `1h` but no informative-pair merge is performed in the visible source.
- **Indicators:** configurable buy/sell EMAs, HMA(50), EMA(100), SMA(9), EWO (EMA lengths 50 and 200, normalized by the candle low), RSI(14), fast RSI(4), and slow RSI(20).
- **Entry:** three long-entry alternatives use fast RSI below 35, price below a configured buy EMA offset, a sell-EMA price filter, positive volume, and EWO thresholds. The second branch adds an RSI-below-25 condition. Entry tags identify `ewo1`, `ewo2`, and `ewolow`.
- **Entry confirmation:** rejects an entry when the proposed order rate is above the last analyzed candle close.
- **Exit:** source combines a price/indicator exit expression with an additional HMA/EMA condition. The expression uses a reduction with logical AND across the listed conditions.
- **Risk settings in source:** stoploss `-0.35`; trailing stop enabled (`trailing_stop_positive=0.01`, offset `0.03`); ROI table is `{'4320': 0}`; protections are empty.


## SMAOffsetProtectOptV1MPreal

- **Class:** `SMAOffsetProtectOptV1MPreal`
- **Source timeframe:** `5m`; informative timeframe is `1h` and the source requests informative data for the current whitelist.
- **Indicators:** configurable buy/sell EMAs, EWO (EMA lengths 50 and 200), and RSI(14).
- **Entry:** two long-entry alternatives require price below the configured buy EMA offset, positive volume, and either EWO above the high threshold with RSI below the configured buy threshold, or EWO below the low threshold.
- **Exit:** price above the configured sell EMA offset with positive volume.
- **Risk settings in source:** stoploss `-0.15`; trailing stop disabled; `minimal_roi={'0': 100.0}`; optional protections are disabled by default; custom leverage returns the lower of 2.0 and the exchange-provided maximum.


