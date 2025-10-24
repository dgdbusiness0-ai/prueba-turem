import { useState } from 'react';
import { View, Text, Button, TextInput } from 'react-native';

export default function AssistantScreen() {
  const [occasion, setOccasion] = useState('date');
  const [style, setStyle] = useState('casual');

  const onSubmit = () => {
    // MVP: Navigates to outfits or shows toast; stub for now
    alert(`Suggesting outfits for ${occasion} in ${style} style`);
  };

  return (
    <View style={{ flex: 1, padding: 16 }}>
      <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 8 }}>Assistant</Text>
      <Text>Occasion</Text>
      <TextInput value={occasion} onChangeText={setOccasion} style={{ borderWidth: 1, padding: 8, marginBottom: 8 }} />
      <Text>Style</Text>
      <TextInput value={style} onChangeText={setStyle} style={{ borderWidth: 1, padding: 8, marginBottom: 8 }} />
      <Button title="Get Suggestions" onPress={onSubmit} />
    </View>
  );
}
