const app = Vue.createApp({
  mixins: [entries_mixin],
  data() {
    return {
      searchedName: '',
      checkedTiers: ["3"],
    }
  },
  computed: {
    filteredEntries() {
      var filteredItems;

      filteredItems = entries.filter((item) =>
        (item.name.toLowerCase().indexOf(this.searchedName.toLowerCase()) > -1));
      filteredItems = filteredItems.filter((item) =>
        (this.checkedTiers.includes(item.tier.toString())));

      return filteredItems;
    },
    item_tiers() {
      return this.get_tiers(this.selectedEntry);
    },
    item_tree() {
      return this.get_tier_tree(this.selectedEntry);
    }
  },
  methods: {
    get_tiers(item) {
      if(!item) {
        return [];
      }
      var tiers = [];
      tiers.push(item);
      if(item.child_id) {
        var child_item = this.findEntrybyId(item.child_id);
        if(child_item) {
          tiers = this.get_tiers(child_item);
          tiers.push(item);
        }
      }
      return tiers;
    },
    get_tier_tree(item) {
      if(!item) {
        return [];
      }
      var root = this.findEntrybyId(item.root_id);
      if(!root) {
        return [];
      }
      var tier2 = entries.filter((item) => (item.child_id == root.id));
      tier2.sort(function(a, b){return a.id - b.id});
      var tier3 = entries.filter((item) =>
        ((item.root_id == root.id) && (item.tier == 3)));
      tier3.sort(function(a, b){return a.child_id - b.child_id});

      return {1: [root], 2: tier2, 3: tier3};
    }
  }
});
const vm = app.mount('#app')
