import React from "react";
import { SafeAreaView } from "react-native";
import RegisterScreen from "./src/RegisterScreen";

export default function App() {
  return (
    <SafeAreaView style={{ flex: 1 }}>
      <RegisterScreen />
    </SafeAreaView>
  );
}
