import java.util.Comparator;
import java.util.Arrays;

int minPopulationToDisplay = 10000;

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
}

void sortCitiesBySize() {
Arrays.sort(cities, Comparator.comparing(City::getPopulation));
}

void draw(){
  background(255);
  drawCities();
  println("c'est ici : " + cities[36549]);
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
  text("Afficher les populations supérieures à " + minPopulationToDisplay, 10, 20);
}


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
