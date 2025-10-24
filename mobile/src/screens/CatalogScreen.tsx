import { useEffect, useState } from 'react';
import { View, Text, FlatList, Button } from 'react-native';
import { API_URL } from '../api/client';

interface Garment { id: number; name: string; type: string; }

export default function CatalogScreen() {
  const [items, setItems] = useState<Garment[]>([]);
  const [token, setToken] = useState<string | null>(null);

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

  useEffect(() => {
    if (!token) return;
    (async () => {
      const res = await fetch(`${API_URL}/catalog/`, { headers: { Authorization: `Bearer ${token}` } });
      const data = await res.json();
      setItems(data);
    })();
  }, [token]);

  return (
    <View style={{ flex: 1, padding: 16 }}>
      <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 8 }}>Catalog</Text>
      <FlatList data={items} keyExtractor={(g) => String(g.id)} renderItem={({ item }) => (
        <View style={{ paddingVertical: 8 }}>
          <Text>{item.name} · {item.type}</Text>
        </View>
      )} />
    </View>
  );
}
