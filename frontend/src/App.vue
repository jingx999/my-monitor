<script setup></script>

<template>
  <v-app>
    <v-app-bar color="primary" flat>
      <v-app-bar-title>行政与电影数据平台</v-app-bar-title>
      <v-spacer></v-spacer>
      <v-btn to="/" variant="text" color="white">行政区划</v-btn>
      <v-btn to="/movies" variant="text" color="white">电影库</v-btn>
    </v-app-bar>

    <v-main>
      <router-view />
    </v-main>
  </v-app>
</template>

<style scoped></style>
