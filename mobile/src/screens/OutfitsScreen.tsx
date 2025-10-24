import { useEffect, useState } from 'react';
import { View, Text, Button, FlatList } from 'react-native';
import { API_URL } from '../api/client';

interface Outfit { id?: number; top_id?: number | null; bottom_id?: number | null; layers_id?: number | null; shoes_id?: number | null; style?: string | null; occasion?: string | null; }

export default function OutfitsScreen() {
  const [token, setToken] = useState<string | null>(null);
  const [baseId, setBaseId] = useState<number>(1);
  const [outfits, setOutfits] = useState<Outfit[]>([]);

  useEffect(() => {
    (async () => {
      const form = new URLSearchParams();
      form.append('username', 'test@example.com');
      form.append('password', 'test1234');
      const res = await fetch(`${API_URL}/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: form.toString() });
      const data = await res.json();
      setToken(data.access_token);
    })();
  }, []);

  const generate = async () => {
    if (!token) return;
    const url = `${API_URL}/outfits/generate?base_garment_id=${baseId}&use=mixed&n=6`;
    const res = await fetch(url, { headers: { Authorization: `Bearer ${token}` } });
    const data = await res.json();
    setOutfits(data);
  };

  return (
    <View style={{ flex: 1, padding: 16 }}>
      <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 8 }}>Outfits</Text>
      <Button title="Generate" onPress={generate} />
      <FlatList data={outfits} keyExtractor={(_, i) => String(i)} renderItem={({ item }) => (
        <View style={{ paddingVertical: 8 }}>
          <Text>Top: {item.top_id} • Bottom: {item.bottom_id} • Layer: {item.layers_id} • Shoes: {item.shoes_id}</Text>
        </View>
      )} />
    </View>
  );
}
