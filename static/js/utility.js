const utility_mixin = {
  methods: {
    filter_by_name(entries, name, filtered) {
      var i = 0;

      if(name.length < 2) {
        return;
      }

      for(entry of entries) {
        if(i >= 5) {
          break;
        }
        if(this.name_match(entry.name, name)) {
          filtered.push(entry);
          i++;
        }
      }
    },
    name_match(entry_name, name) {
      return (entry_name.toLowerCase().indexOf(name.toLowerCase()) > -1);
    }
  }
}
