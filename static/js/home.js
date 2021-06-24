const app = Vue.createApp({
  mixins: [utility_mixin],
  data() {
    return {
      searchedName: '',
    }
  },
  computed: {
    filteredEntries() {
      var filtered = [];

      this.filter_by_name(entries, this.searchedName, filtered);
      this.filter_by_name(items, this.searchedName, filtered);

      return filtered;
    }
  },
  methods: {
    get_entry_href(entry) {
      var href = entry.is_god? "gods/?entry=": "items/?entry=";
      href += entry.name;
      return href;
    }
  }
});
const vm = app.mount('#app')
