const app = Vue.createApp({
  data() {
    return {
      godName: '',
    }
  },
  computed: {
    filtered_gods() {
      var filtered = [];

      this.filter_by_name(entries, godName, filtered);
      return filtered;
    }
  },
  methods: {
    filter_by_name(entries, name, filtered) {
      var i = 0;

      if(name.length < 2) {
        return;
      }

      for(god of entries) {
        if(i >= 10) {
          break;
        }
        if(this.name_match(name, god.name)) {
          filtered.push(god);
          i++;
        }
      }
    },
    name_match(entry_name) {
      return (entry_name.toLowerCase().indexOf(this.searchedName.toLowerCase()) > -1);
    }
  }
});
//const vm = app.mount('#app')
