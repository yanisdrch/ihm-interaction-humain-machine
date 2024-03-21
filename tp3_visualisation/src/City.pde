class City {
  int postalcode;
  String name;
  float x;
  float y;
  float population;
  float density;

  // Variables membres pour les bornes de densité et de population
  float minDensity;
  float maxDensity;
  float minDiameter;
  float maxDiameter;
  float minPopulation;
  float maxPopulation;
  color minColor;
  color maxColor;
  
  String cityName;

  // Constructeur de la classe City
    City(int postalcode, String name, float x, float y, float population) {
      this.postalcode = postalcode;
    this.name = name;
    this.x = x;
    this.y = y;
    this.population = population;
    this.density = population / 100; // Calcul de la densité (par exemple, population / 100)
            this.cityName = name;
  }
  
    boolean highlighted = false;
  
  public int getPopulation() {
        return (int) this.population; // Convertir la population en int si elle est de type float
    }
boolean contains(int px, int py) {
    float radius = minDiameter;
    float centerX = map(x, minX, maxX, 0, width);
    float centerY = map(y, minY, maxY, height, 0);
    return dist(centerX, centerY, px, py) <= radius + 1;
  }
  // Fonction de dessin pour afficher la ville avec les attributs de densité et de population
  void draw() {
    // Encoder la densité avec la taille de la marque
    float diameter = map(density, minDensity, maxDensity, minDiameter, maxDiameter);
    // Encoder la population avec la couleur de la marque
    color cityColor = mapColor(population);
    
    fill(cityColor); // Appliquer la couleur de remplissage
    ellipse(map(x, minX, maxX, 0, width), map(y, minY, maxY, height, 0), diameter, diameter); // Dessiner la marque de la ville
    
  if (highlighted) {
    fill(0, 255, 0); // Green color for highlighting
    float centerX = map(x, minX, maxX, 0, width);
    float centerY = map(y, minY, maxY, height, 0);
    float textX = centerX + diameter / 2;
    float textY = centerY;
    
    textAlign(CENTER, CENTER); // Align text vertically
    fill(255, 255, 255, 100); // Translucent white for the rectangle
    rect(textX, textY, textWidth(name), 20); // Draw rectangle with width based on text width
    fill(0); // Black color for text
    text(name, textX, textY); // Display city name
  }
  ellipse(map(x, minX, maxX, 0, width), map(y, minY, maxY, height, 0), diameter, diameter);
  }

  // Fonction pour mapper la couleur en fonction de la population
  color mapColor(float population) {
    float normalizedPopulation = map(population, minPopulation, maxPopulation, 0, 1);
    return lerpColor(minColor, maxColor, normalizedPopulation); // Interpoler entre les couleurs minimale et maximale
  }
}
