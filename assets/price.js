/* Odyssey prices: one flat price per lawn size, in whole cents. Over 12,000 sq ft gets a custom quote. */
(function (root) {
  var SIZES = {
    small:  { name: 'Small',  range: 'Up to 4,000 sq ft',     weekly: 4900, biweekly: 7500,  fwc: 6500 },
    medium: { name: 'Medium', range: '4,000 to 8,000 sq ft',  weekly: 6080, biweekly: 9120,  fwc: 8800 },
    large:  { name: 'Large',  range: '8,000 to 12,000 sq ft', weekly: 7120, biweekly: 10680, fwc: 13200 }
  };
  function tenOff(cents) { return Math.floor((cents * 9 + 5) / 10); }
  function money(cents) { var d = (cents / 100).toFixed(2); return '$' + d.replace(/\.00$/, ''); }
  /* Tennessee check: weed control may not be offered there. City choice, "TN", or a 380/381 ZIP all count.
     Germantown Road runs through Olive Branch, MS, so a town name only counts after a comma. */
  function isTennessee(city, address) {
    return city === 'germantown' || city === 'collierville' ||
      /\b(tn|tenn|tennessee)\b|\b38[01]\d\d\b|,\s*(germantown|collierville|memphis)\b/i.test(address || '');
  }
  var api = { SIZES: SIZES, tenOff: tenOff, money: money, isTennessee: isTennessee };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.OdysseyPrice = api;
})(typeof window !== 'undefined' ? window : this);
