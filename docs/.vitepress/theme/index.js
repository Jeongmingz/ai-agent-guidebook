import DefaultTheme from 'vitepress/theme'
import Layout from './Layout.vue'
import TrackSwitcher from './TrackSwitcher.vue'
import './primer.css'

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    app.component('TrackSwitcher', TrackSwitcher)
  }
}
