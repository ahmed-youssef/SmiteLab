const app = Vue.createApp({
  mixins: [utility_mixin],
  data() {
    return {
      godName: '',
      godLevel: 20,
      selectedGod: null,
      itemName: '',
      selectedItems: [
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'}
      ],
      itemNum: 0
    }
  },
  computed: {
    filteredGods() {
      var filtered = [];
      if(this.selectedGod) {
        return [];
      }
      this.filter_by_name(entries, this.godName, filtered);
      return filtered;
    },
    validItems() {
      var valid_items = [];
      for(item of items) {
        if(is_item_valid(item)) {
        }
      }
      return valid_items;
    },
    filteredItems() {
      var valid_items = [];
      var filtered = [];
      for(item of items) {
        if(this.is_item_valid(item)) {
          valid_items.push(item);
        }
      }
      this.filter_by_name(valid_items, this.itemName, filtered);
      return filtered;
    },
    computedStats() {
      var stats = {flat_pen: 0, percent_pen: 0, cdr: 0, ccr: 0, crit: 0, lifesteal: 0, speed: 0, passives: []};
      stats.power = 
        Math.round(this.selectedGod.power+this.selectedGod.power_pl*this.godLevel);
      stats.health = 
        Math.round(this.selectedGod.health+this.selectedGod.health_pl*this.godLevel);
      stats.hp5 = 
        Math.round((this.selectedGod.hp5+this.selectedGod.hp5_pl*this.godLevel)*10)/10;
      stats.mana = 
        Math.round(this.selectedGod.mana+this.selectedGod.mana_pl*this.godLevel);
      stats.mp5 = 
        Math.round((this.selectedGod.mp5+this.selectedGod.mp5_pl*this.godLevel)*10)/10;
      stats.attack_speed = 
        Math.round((this.selectedGod.attack_speed+this.selectedGod.attack_speed_pl*this.godLevel)*100);
      stats.attack_dmg = 
        Math.round(this.selectedGod.attack_dmg+this.selectedGod.attack_dmg_pl*this.godLevel);
      stats.phys_prots = 
        Math.round(this.selectedGod.phys_prot+this.selectedGod.phys_prot_pl*this.godLevel);
      stats.magical_prots =
        Math.round(this.selectedGod.magic_prot+this.selectedGod.magic_prot_pl*this.godLevel);
      for(item of this.selectedItems) {
        if(item.id == 0) {
          continue;
        }
        for(stat of item.stats) {
          switch(stat.Description) {
            case "Movement Speed":
              stats.speed += parseInt(stat.Value);
              break;
            case "Physical Power":
              if(this.selectedGod.is_phys) {
                stats.power += parseInt(stat.Value);
              }
              break;
            case "Magical Power":
              if(!this.selectedGod.is_phys) {
                stats.power += parseInt(stat.Value);
              }
              break;
            case "Health":
              stats.health += parseInt(stat.Value);
              break;
            case "HP5":
              stats.hp5 += parseInt(stat.Value); 
              break;
            case "Mana":
              stats.mana += parseInt(stat.Value); 
              break;
            case "MP5":
              stats.mp5 += parseInt(stat.Value); 
              break;
            case "Attack Speed":
              stats.attack_speed += parseInt(stat.Value); 
              break;
            case "Basic Attack Damage":
              stats.attack_dmg += parseInt(stat.Value); 
              break;
            case "Physical Protection":
              stats.phys_prots += parseInt(stat.Value); 
              break;
            case "Magical Protection":
              stats.magical_prots += parseInt(stat.Value); 
              break;
            case "Physical Penetration":
              if(this.selectedGod.is_phys) {
                if(stat.Value.includes("%")) {
                  stats.percent_pen += parseInt(stat.Value); 
                } else {
                  stats.flat_pen += parseInt(stat.Value); 
                }
              }
              break;
            case "Magical Penetration":
              if(!this.selectedGod.is_phys) {
                if(stat.Value.includes("%")) {
                  stats.percent_pen += parseInt(stat.Value); 
                } else {
                  stats.flat_pen += parseInt(stat.Value); 
                }
              }
              break;
            case "Cooldown Reduction":
              stats.cdr += parseInt(stat.Value); 
              break;
            case "Crowd Control Reduction":
              stats.ccr += parseInt(stat.Value); 
              break;
            case "Critical Strike Chance":
              stats.crit += parseInt(stat.Value); 
              break;
            case "Physical Lifesteal":
              if(this.selectedGod.is_phys) {
                stats.lifesteal += parseInt(stat.Value); 
              }
              break;
            case "Magical Lifesteal":
              if(!this.selectedGod.is_phys) {
                stats.lifesteal += parseInt(stat.Value); 
              }
              break;
          }
        }
        if(item.passive != "") {
          stats.passives.push(item.passive);
        }
      }
      stats.speed = this.selectedGod.speed*(100+stats.speed)/100;
      if(stats.speed > 457) {
        if(stats.speed <= 540.5) {
          stats.speed = 457 + 0.8*(stats.speed - 457);
        } else {
          stats.speed = 523.8 + 0.5*(stats.speed - 540.5);
        }
      }
      stats.speed = Math.round(stats.speed);
      if(this.selectedGod.is_phys) {
        stats.power = Math.min(stats.power, 400);
        stats.attack_dmg += stats.power;
        stats.lifesteal = Math.min(stats.lifesteal, 100);
      } else {
        stats.power = Math.min(stats.power, 900);
        stats.attack_dmg += stats.power*20/100;
        stats.lifesteal = Math.min(stats.lifesteal, 65);
      }
      stats.attack_speed = Math.min(stats.attack_speed/100, 2.5);
      stats.crit = Math.min(stats.crit, 100);
      stats.flat_pen = Math.min(stats.flat_pen, 50);
      stats.percent_pen = Math.min(stats.percent_pen, 40);
      stats.health = Math.min(stats.health, 5500);
      stats.hp5 = Math.min(stats.hp5, 100);
      stats.phys_prots = Math.min(stats.phys_prots, 325);
      stats.magical_prots = Math.min(stats.magical_prots, 325);
      stats.ccr = Math.min(stats.ccr, 40);
      stats.speed = Math.min(stats.speed, 1000);
      stats.cdr = Math.min(stats.cdr, 40);
      stats.mana = Math.min(stats.mana, 4000);
      stats.mp5 = Math.min(stats.mp5, 100);
      return stats;
    }
  },
  methods: {
    god_selected(god) {
      this.godName = god.name;
      this.selectedGod = god;
    },
    item_selected(item) {
      if(this.itemNum == 6) {
        return;
      }
      for(var i = 0; i < 6; i++) {
        if(this.selectedItems[i].id == 0) {
          this.selectedItems[i] = item;
          this.itemNum++;
          break;
        }
      }
      this.itemName = '';
      return;
    },
    is_item_valid(item) {
      if(this.name_match(item.restricted_roles, this.selectedGod.role)) {
        return false;
      }
      for(selected_item of this.selectedItems) {
        if(selected_item.id == 0) {
          continue;
        }
        if(item.id == selected_item.id) {
          return false;
        }
        if(item.is_starter && selected_item.is_starter) {
          return false;
        }
      }
      if(this.selectedGod.is_phys) {
        if(!item.is_phys) {
          return false;
        }
      } else {
        if(!item.is_magical) {
          return false;
        }
      }
      return true;
    },
    reset_god() {
      this.selectedItems = [
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'},
        {id: 0, icon_img: '/static/img/select_item.png'}];
      this.itemName = '';
      this.selectedGod = null;
      this.godName = '';
    },
    reset_item(id) {
      if(id == 0) {
        return;
      }
      for(var i = 0; i < 6; i++) {
        if(this.selectedItems[i].id == id) {
          this.selectedItems[i] = {id: 0, icon_img: '/static/img/select_item.png'};
          this.itemNum--;
          break;
        }
      }
    }
  }
});
const vm = app.mount('#app')
