import { StatusBar } from 'expo-status-bar';
import { SafeAreaView } from 'react-native';
import RootNavigator from './src/navigation';

export default function App() {
  return (
    <SafeAreaView style={{ flex: 1 }}>
      <RootNavigator />
      <StatusBar style="auto" />
    </SafeAreaView>
  );
}
