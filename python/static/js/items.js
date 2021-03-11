const app = Vue.createApp({
  mixins: [entries_mixin],
  data() {
    return {
      searchedName: '',
      checkedTiers: ["1", "2", "3"],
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
    }
  },
  methods: {
    get_tier_tree(item) {
      if(item.child_id == 0) {
        return item.name;
      }
      return this.get_tier_tree(this.findEntrybyId(item.child_id)) + " => " + item.name;
    }
  }
});
const vm = app.mount('#app')
