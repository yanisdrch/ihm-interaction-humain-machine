class City {
  int postalcode;
  String name;
  float x;
  float y;
  float population;
  float density;

  float minDensity;
  float maxDensity;
  float minDiameter;
  float maxDiameter;
  float minPopulation;
  float maxPopulation;
  color minColor;
  color maxColor;
  
  String cityName;
  
  boolean selected = false;

    City(int postalcode, String name, float x, float y, float population) {
      this.postalcode = postalcode;
    this.name = name;
    this.x = x;
    this.y = y;
    this.population = population;
    this.density = population / 100; 
            this.cityName = name;
  }
  
    boolean highlighted = false;
  
  public int getPopulation() {
        return (int) this.population; 
    }
boolean contains(int px, int py) {
    float radius = minDiameter;
    float centerX = map(x, minX, maxX, 0, width);
    float centerY = map(y, minY, maxY, height, 0);
    return dist(centerX, centerY, px, py) <= radius + 1;
  }
  void draw() {
  float diameter = pow(map(density, minDensity, maxDensity, minDiameter, maxDiameter), 1.5);
    color cityColor = mapColor(population);

    fill(cityColor);
    ellipse(map(x, minX, maxX, 0, width), map(y, minY, maxY, height, 0), diameter, diameter);

  if (highlighted) {
    fill(0, 255, 0); 
    float centerX = map(x, minX, maxX, 0, width);
    float centerY = map(y, minY, maxY, height, 0);
    float textX = centerX + diameter / 2 + 10; 
    float textY = centerY - 10; 

    textAlign(CENTER, CENTER); 
    fill(255, 255, 255, 100);
    float rectWidth = textWidth(name) + 10; 
    float rectHeight = 20; 
    rect(textX - rectWidth / 2, textY - rectHeight / 2, rectWidth, rectHeight); 
  if (selected) {
    fill(255, 0, 0); 
  } else {
    fill(0); 
  }    text(name, textX, textY); 
  }
  ellipse(map(x, minX, maxX, 0, width), map(y, minY, maxY, height, 0), diameter, diameter);
  }

  color mapColor(float population) {
    float normalizedPopulation = map(population, minPopulation, maxPopulation, 0, 1);
    return lerpColor(minColor, maxColor, normalizedPopulation); 
  }
  

}
