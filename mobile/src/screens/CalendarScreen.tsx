import { useEffect, useState } from 'react';
import { View, Text, Button } from 'react-native';
import { CalendarList } from 'react-native-calendars';
import { API_URL } from '../api/client';

interface Event { id: number; outfit_id: number; date: string; status: string; }

export default function CalendarScreen() {
  const [token, setToken] = useState<string | null>(null);
  const [events, setEvents] = useState<Event[]>([]);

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
      const res = await fetch(`${API_URL}/calendar/`, { headers: { Authorization: `Bearer ${token}` } });
      const data = await res.json();
      setEvents(data);
    })();
  }, [token]);

  return (
    <View style={{ flex: 1, padding: 16 }}>
      <Text style={{ fontSize: 24, fontWeight: 'bold', marginBottom: 8 }}>Planner</Text>
      <CalendarList pastScrollRange={0} futureScrollRange={3} />
      <Button title="Refresh" onPress={() => token && fetch(`${API_URL}/calendar/`, { headers: { Authorization: `Bearer ${token}` } }).then(r=>r.json()).then(setEvents)} />
    </View>
  );
}
