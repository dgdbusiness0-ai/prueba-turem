import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import WardrobeScreen from '../screens/WardrobeScreen';
import CatalogScreen from '../screens/CatalogScreen';
import OutfitsScreen from '../screens/OutfitsScreen';
import AssistantScreen from '../screens/AssistantScreen';
import CalendarScreen from '../screens/CalendarScreen';

export type RootStackParamList = {
  Wardrobe: undefined;
  Catalog: undefined;
  Outfits: undefined;
  Assistant: undefined;
  Calendar: undefined;
};

const Stack = createNativeStackNavigator<RootStackParamList>();

export default function RootNavigator() {
  return (
    <NavigationContainer>
      <Stack.Navigator initialRouteName="Wardrobe">
        <Stack.Screen name="Wardrobe" component={WardrobeScreen} />
        <Stack.Screen name="Catalog" component={CatalogScreen} />
        <Stack.Screen name="Outfits" component={OutfitsScreen} />
        <Stack.Screen name="Assistant" component={AssistantScreen} />
        <Stack.Screen name="Calendar" component={CalendarScreen} />
      </Stack.Navigator>
    </NavigationContainer>
  );
}
