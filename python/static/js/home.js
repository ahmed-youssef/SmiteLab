const app = Vue.createApp({
  data() {
    return {
      searchedName: '',
    }
  },
  computed: {
    filteredEntries() {
      var filtered = [];
      var i = 0;

      if(this.searchedName.length < 2) {
        return [];
      }

      for(god of entries) {
        if(i >= 10) {
          break;
        }
        if(this.name_match(god.name)) {
          god.is_god = true;
          filtered.push(god);
          i++;
        }
      }
      for(item of items) {
        if(i >= 10) {
          break;
        }
        if(this.name_match(item.name)) {
          item.is_god = false;
          filtered.push(item);
          i++;
        }
      }
      return filtered;
    }
  },
  methods: {
    name_match(entry_name) {
      return (entry_name.toLowerCase().indexOf(this.searchedName.toLowerCase()) > -1);
    },
    get_entry_href(entry) {
      var href = entry.is_god? "gods/?entry=": "items/?entry=";
      href += entry.name;
      return href;
    }
  }
});
const vm = app.mount('#app')
