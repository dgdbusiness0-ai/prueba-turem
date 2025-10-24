import { useEffect, useState } from 'react';
import { View, Text, Button, FlatList, Image } from 'react-native';
import * as ImagePicker from 'expo-image-picker';
import { API_URL, api } from '../api/client';

interface Garment {
  id: number;
  name: string;
  type: string;
  image_url?: string;
  dominant_color?: string;
}

export default function WardrobeScreen({ navigation }: any) {
  const [items, setItems] = useState<Garment[]>([]);
  const [token, setToken] = useState<string | null>(null);

  useEffect(() => {
    // TODO: Replace with real auth; for now, create temp user and login
    (async () => {
      try {
        await api('/auth/register', { method: 'POST', body: JSON.stringify({ email: 'test@example.com', password: 'test1234' }) });
      } catch {}
      const form = new URLSearchParams();
      form.append('username', 'test@example.com');
      form.append('password', 'test1234');
      const res = await fetch(`${API_URL}/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: form.toString() });
      const data = await res.json();
      setToken(data.access_token);
    })();
  }, []);

  useEffect(() => {
    if (!token) return;
    (async () => {
      const res = await fetch(`${API_URL}/wardrobe/`, { headers: { Authorization: `Bearer ${token}` } });
      const data = await res.json();
      setItems(data);
    })();
  }, [token]);

  const pickAndUpload = async () => {
    const result = await ImagePicker.launchImageLibraryAsync({ mediaTypes: ImagePicker.MediaTypeOptions.Images, quality: 0.8 });
    if (result.canceled) return;
    const asset = result.assets[0];
    if (!asset.uri) return;
    const file = await fetch(asset.uri).then(r => r.blob());
    const form = new FormData();
    form.append('name', 'Uploaded');
    form.append('type', 'tshirt');
    form.append('file', file as any);
    const res = await fetch(`${API_URL}/wardrobe/upload`, { method: 'POST', headers: { Authorization: `Bearer ${token}` }, body: form as any });
    const data = await res.json();
    setItems((prev) => [data, ...prev]);
  };

  return (
    <View style={{ flex: 1, padding: 16 }}>
      <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 8 }}>My Wardrobe</Text>
      <Button title="Pick & Upload" onPress={pickAndUpload} />
      <Button title="Browse Catalog" onPress={() => navigation.navigate('Catalog')} />
      <FlatList data={items} keyExtractor={(g) => String(g.id)} renderItem={({ item }) => (
        <View style={{ flexDirection: 'row', alignItems: 'center', paddingVertical: 8 }}>
          {item.image_url ? <Image source={{ uri: item.image_url.startsWith('http') ? item.image_url : `${API_URL.replace(/\\/g,'/')}/${item.image_url}` }} style={{ width: 48, height: 48, marginRight: 12 }} /> : null}
          <Text>{item.name} · {item.type}</Text>
        </View>
      )} />
    </View>
  );
}
