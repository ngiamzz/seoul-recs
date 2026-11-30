// Add places here. category: "Restaurants" | "Bars" | "Cafes & Desserts" | "Others"
// tried: true = we went, false = recommended but not tried, omit if unknown.
// instagram is optional; map links are generated from `mapQuery` (or `name` + " Seoul").
const PLACES = [
  {
    name: "Seongsu Baking Studio",
    category: "Cafes & Desserts",
    area: "Seongsu",
    tried: true,
    note: "Famous for the ham and butter baguette. The croissant and salt bread are great too.",
    instagram: "https://www.instagram.com/seongsu_baking_studio/",
  },
  {
    name: "Apgujeong Sanghoe",
    category: "Restaurants",
    area: "Apgujeong",
    tried: true,
    note: "Perilla oil noodles and fried chicken. Super good comfort food — Dom asked to come back the next day. Try to reserve.",
    instagram: "https://www.instagram.com/apgujeong_sanghoe/",
  },
  {
    name: "Bar Cham",
    category: "Bars",
    tried: true,
    note: "Excellent, very unusual cocktails. Expect a long wait on weekends (we waited 9pm to midnight on a Friday, hitting two other bars in between).",
  },
  {
    name: "Hanwoo Wine",
    category: "Restaurants",
    tried: true,
    note: "Just beef and wine. Very simple — for people who really appreciate beef.",
  },
  {
    name: "Mr Ahn's Craft Makgeolli",
    category: "Bars",
    tried: true,
    note: "Drinks were ok, but the food is excellent and creative — modern fusion. Also recommended by a friend who lives there.",
  },
  {
    name: "Jungsik",
    category: "Restaurants",
    area: "Cheongdam",
    tried: true,
    note: "Michelin-starred modern Korean. Really nice, and not a crazy price for Michelin.",
  },
  {
    name: "Cobbler",
    category: "Bars",
    tried: true,
    note: "Great.",
  },
  {
    name: "Pono Buono",
    category: "Restaurants",
    tried: false,
    note: "Recommended by a friend who lives there.",
  },
  {
    name: "Yoo Yong Wook BBQ Lab",
    category: "Restaurants",
    tried: false,
    note: "Korean BBQ. Recommended by a friend who lives there.",
    mapQuery: "유용욱 바베큐 연구소",
  },
  {
    name: "Oldies Taco",
    category: "Restaurants",
    note: "Tacos.",
  },
  {
    name: "Mongtan",
    category: "Restaurants",
    note: "Korean BBQ.",
  },
  {
    name: "Modern Shabu House",
    category: "Restaurants",
    tried: false,
  },
  {
    name: "Samwon Garden",
    category: "Restaurants",
    tried: false,
  },
  {
    name: "Chadol Sopung",
    category: "Restaurants",
    tried: false,
  },
  {
    name: "Titasan",
    category: "Cafes & Desserts",
    tried: false,
    note: "Dessert and wine.",
  },
];
