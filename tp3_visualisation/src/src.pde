import java.util.Comparator;
import java.util.Arrays;
import controlP5.*;

ControlP5 cp5;
color[] colors = {color(255, 0, 0), color(0, 255, 0), color(0, 0, 255)};
String[] descriptions = {"Population élevée", "Population moyenne", "Population faible"};


int minPopulationToDisplay = 10000;

int minPopulationValue = 10000;
int maxPopulationValue = 1000000; // Valeur maximale par défaut

String[] lines;
City[] cities;

float minX, maxX;
float minY, maxY;
int totalCount;
int minPopulation, maxPopulation;
int minSurface, maxSurface;
int minAltitude, maxAltitude;

int xColumn = 1;
int yColumn = 2;

City highlightedCity = null;


void setup() {
  size(800,800);
  readData();
  sortCitiesBySize();
    cp5 = new ControlP5(this);
  
  // Création du slider pour la population minimale
  cp5.addSlider("minPopulationValue")
     .setPosition(10, height - 60)
     .setRange(0, 50000) // Plage de valeurs pour la population minimale
     .setNumberOfTickMarks(51) // 51 marques de graduation pour la plage de 0 à 100 000
     .setSize(200, 20)
     .setValue(minPopulationValue);
  
  // Création du slider pour la population maximale
  //cp5.addSlider("maxPopulationValue")
   //  .setPosition(10, height - 30)
   //  .setRange(0, 1000000) // Plage de valeurs pour la population maximale
   //  .setSize(200, 20)
//  .setValue(maxPopulationValue);
}

void sortCitiesBySize() {
Arrays.sort(cities, Comparator.comparing(City::getPopulation));
}

void draw(){
  background(255);
  drawCities();
  println("c'est ici : " + cities[36549]);
    fill(0);
  text("Population minimale : " + minPopulationValue, 58, height - 80); // Décalage vers le haut
    //text("Population maximale: " + maxPopulationValue, 10, height - 50); // Décalage vers le haut
     // for (int i = 0; i < colors.length; i++) {
    //fill(colors[i]);
    //rect(width - 200, 20 + i * 30, 20, 20); // Draw a small rectangle with the color
    //fill(0);
    //text(descriptions[i], width - 170, 35 + i * 30); // Draw the description next to the rectangle
  //}
}

void readData() {
  lines = loadStrings("villes.tsv");
  parseInfo(lines[0]);
  cities = new City[totalCount];
  
  float minDensity = Float.MAX_VALUE;
  float maxDensity = Float.MIN_VALUE;
  float minDiameter = 5; 
  float maxDiameter = 20; 
  float minPopulation = Float.MAX_VALUE;
  float maxPopulation = Float.MIN_VALUE;
  color minColor = color(200, 200, 255); // Bleu clair 
  color maxColor = color(255, 0, 0); // Rouge
  
  for (int i = 2 ; i < lines.length ; ++i) {
    String[] columns = split(lines[i], '\t');
    int postalcode = int(columns[0]);
    String name = columns[4];
    float x = float(columns[xColumn]);
    float y = float(columns[yColumn]);
    float population = float(columns[5]);
    cities[i-2] = new City(postalcode, name, x, y, population);
    
    minDensity = min(minDensity, cities[i-2].density);
    maxDensity = max(maxDensity, cities[i-2].density);
    minPopulation = min(minPopulation, population);
    maxPopulation = max(maxPopulation, population);
  }

  // Attribuer les bornes à chaque ville
  for (City city : cities) {
    city.minDensity = minDensity;
    city.maxDensity = maxDensity;
    city.minDiameter = minDiameter;
    city.maxDiameter = maxDiameter;
    city.minPopulation = minPopulation;
    city.maxPopulation = maxPopulation;
    city.minColor = minColor;
    city.maxColor = maxColor;
  }
}

void drawCities() {
  for (City city : cities) {
    if (city.getPopulation() > minPopulationToDisplay) {
      city.draw();
    }
  }
  
  fill(0);
//text("Afficher les populations supérieures à " + minPopulationToDisplay, 10 + textWidth("Afficher les populations supérieures à "), 20);
  // Affichage de la légende de la palette de couleurs
  int legendX = 10;
  int legendY = 20;
  int legendWidth = 20;
  int legendHeight = 200;
  int colorStep = legendHeight / 10;
  

}

//color mapColor(float populationThreshold) {
 // float normalizedPopulation = map(populationThreshold, minPopulationToDisplay, maxPopulationValue, 0, 1);
 // return lerpColor(color(200, 200, 255), color(255, 0, 0), normalizedPopulation);
//}


void parseInfo(String line) {
  String infoString = line.substring(2);
  String[] infoPieces = split(infoString, ',');
  totalCount = int(infoPieces[0]);
  minX = float(infoPieces[1]);
  maxX = float(infoPieces[2]);
  minY = float(infoPieces[3]);
  maxY = float(infoPieces[4]);
  minPopulation = int(infoPieces[5]);
  maxPopulation = int(infoPieces[6]);
  minSurface = int(infoPieces[7]);
  maxSurface = int(infoPieces[8]);
  minAltitude = int(infoPieces[9]);
  maxAltitude = int(infoPieces[10]);
}

void keyPressed() {
 
  if (keyCode == UP) {
    minPopulationToDisplay *= 2; 
  }
  else if (keyCode == DOWN) {
    minPopulationToDisplay /= 2; 
  }
  
  
  redraw();
}


void mouseMoved() {
  highlightedCity = null;
  int maxPopulation = -1;

  for (City city : cities) {
    if (city.contains(mouseX, mouseY) && city.population > maxPopulation) {
      highlightedCity = city;
      maxPopulation = (int) city.population;
    }
  }

  for (City city : cities) {
    city.highlighted = (city == highlightedCity);
  }

  redraw(); 
}

City pick(int px, int py) { for (int i = cities.length - 1; i >= 0; i--) { if (cities[i].contains(px, py)) { return cities[i]; } } return null; }

void mouseClicked() {
  if (highlightedCity != null) {
    highlightedCity.selected = !highlightedCity.selected;
  }
  redraw(); // Redraw with updated selections
}

// Fonction appelée lors du changement de valeur du slider de population minimale
void controlEvent(ControlEvent theEvent) {
  if (theEvent.isFrom("minPopulationValue")) {
    minPopulationValue = (int) theEvent.getValue(); // Mise à jour de la valeur de population minimale
    updateMinPopulationToDisplay(); // Mise à jour de minPopulationToDisplay
    redraw(); // Redessiner la carte
  }
  
  if (theEvent.isFrom("maxPopulationValue")) {
    maxPopulationValue = (int) theEvent.getValue(); // Mise à jour de la valeur de population maximale
    updateMinPopulationToDisplay(); // Mise à jour de minPopulationToDisplay
    redraw(); // Redessiner la carte
  }
}

// Fonction pour mettre à jour minPopulationToDisplay en fonction des valeurs des sliders
void updateMinPopulationToDisplay() {
  minPopulationToDisplay = minPopulationValue; // Utiliser la valeur de population minimale comme valeur de minPopulationToDisplay
}
