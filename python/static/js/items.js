const app = Vue.createApp({
  mixins: [entries_mixin],
  data() {
    return {
      searchedName: '',
    }
  },
  computed: {
    filteredEntries() {
      var filteredItems;

      filteredItems = entries.filter((entry) =>
        (entry.name.toLowerCase().indexOf(this.searchedName.toLowerCase()) > -1));

      return filteredItems;
    }
  }
});
const vm = app.mount('#app')
