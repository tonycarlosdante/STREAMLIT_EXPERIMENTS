# 📊 Streamlit Analytics Laboratory

A comprehensive platform for data visualization testing with AI-powered insights, built with Streamlit, Plotly, Bokeh, and multiple LLM integrations.

## 🚀 Features

### 📈 Visualization Testing
- **Basic Charts**: Line, bar, scatter, pie charts with both Plotly and Bokeh
- **Advanced Charts**: 3D plots, heatmaps, animated charts, subplots
- **Interactive Dashboards**: Real-time filtering, cross-filtering between charts

### 🎨 UI/UX Experiments
- **Sidebar Tests**: Various sidebar layouts, collapsible sections
- **Layout Experiments**: Columns, containers, tabs, expanders, custom styling
- **Responsive Design**: Mobile-friendly layouts and adaptive components

### 🤖 AI-Powered Insights
- **Data Analysis Agent**: Automated statistical analysis and insights
- **Chart Interpretation**: AI-powered chart analysis and explanations
- **Insight Generation**: Business insights and recommendations
- **Report Writing**: Automated analytical report generation

### ⚙️ Advanced Features
- **Multiple LLM Support**: OpenAI, Anthropic, Google Gemini, Ollama
- **Cost Tracking**: Monitor AI usage and estimated costs
- **Export Capabilities**: Download charts, data, and reports
- **Modular Architecture**: Easy to extend and customize

## 🏗️ Project Structure

```
streamlit_analytics_lab/
├── main.py                 # Main Streamlit application
├── requirements.txt        # Project dependencies
├── .env.template          # Environment variables template
├── README.md              # This file
├── config/
│   ├── settings.py        # App configuration
│   └── llm_config.py      # LLM provider configurations
├── pages/
│   ├── basic_charts.py    # Basic chart testing
│   ├── advanced_charts.py # Advanced visualizations
│   ├── interactive_dashboard.py # Interactive dashboards
│   ├── sidebar_tests.py   # Sidebar experiments
│   ├── layout_experiments.py # Layout testing
│   └── ai_insights.py     # AI-powered analysis
├── components/
│   ├── utils.py           # Utility functions
│   ├── filters.py         # Reusable filter components
│   └── charts.py          # Chart generation functions
├── ai_agents/
│   └── llm_interface.py   # LLM integration interface
└── data/
    └── sample_data/       # Sample datasets (optional)
```

## 🛠️ Installation

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd streamlit_analytics_lab
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (optional for AI features)**
   ```bash
   cp .env.template .env
   # Edit .env file with your API keys
   ```

4. **Run the application**
   ```bash
   streamlit run main.py
   ```

## 🔑 AI Configuration (Optional)

To use AI-powered features, you'll need API keys from one or more providers:

### OpenAI (Recommended)
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create an API key
3. Add to `.env`: `OPENAI_API_KEY=your_key_here`

### Anthropic Claude
1. Visit [Anthropic Console](https://console.anthropic.com/)
2. Create an API key
3. Add to `.env`: `ANTHROPIC_API_KEY=your_key_here`

### Google Gemini
1. Visit [Google AI Studio](https://ai.google.dev/)
2. Create an API key
3. Add to `.env`: `GOOGLE_API_KEY=your_key_here`

### Ollama (Local Models)
1. Install [Ollama](https://ollama.ai/)
2. Pull a model: `ollama pull llama2`
3. No API key required!

## 📚 Usage Guide

### Basic Charts
- Test fundamental chart types with both Plotly and Bokeh
- Compare rendering performance and features
- Experiment with different styling options

### Advanced Charts
- Explore 3D visualizations and complex chart types
- Test animated charts and interactive features
- Create multi-chart dashboards

### Interactive Dashboard
- Build dynamic dashboards with real-time filtering
- Test cross-filtering between multiple charts
- Experiment with different layout arrangements

### Sidebar Tests
- Test various sidebar configurations
- Experiment with different widget types
- Test collapsible sections and navigation

### Layout Experiments
- Test responsive design patterns
- Experiment with custom CSS styling
- Test grid systems and card layouts

### AI Insights
- Upload data for AI-powered analysis
- Get automated chart interpretations
- Generate business insights and reports
- Test different LLM providers

## 🎯 Key Components

### Filters (`components/filters.py`)
- Date range filters
- Categorical filters
- Numeric range filters
- Text search filters
- Advanced filter builder

### Charts (`components/charts.py`)
- Line charts
- Bar charts
- Scatter plots
- Histograms
- Box plots
- Heatmaps
- Correlation matrices

### Utils (`components/utils.py`)
- Data validation
- Statistical calculations
- Export functions
- Formatting utilities

### AI Agents (`ai_agents/llm_interface.py`)
- Multi-provider LLM interface
- Data analysis functions
- Chart interpretation
- Report generation

## 🔧 Customization

### Adding New Chart Types
1. Add function to `components/charts.py`
2. Update chart selection in relevant pages
3. Test with both Plotly and Bokeh

### Adding New AI Providers
1. Update `config/llm_config.py`
2. Add provider logic to `ai_agents/llm_interface.py`
3. Test integration

### Custom Styling
1. Add CSS to page files or `components/utils.py`
2. Use Streamlit's theming system
3. Test responsive behavior

## 📊 Sample Data

The application generates synthetic data for testing purposes. You can also:
- Upload your own CSV files
- Connect to databases (extend as needed)
- Use API data sources (extend as needed)

## 🚨 Troubleshooting

### Common Issues

**Import Errors**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check Python version compatibility (3.8+)

**AI Features Not Working**
- Verify API keys in `.env` file
- Check internet connection for cloud providers
- For Ollama, ensure service is running locally

**Chart Rendering Issues**
- **Important**: Streamlit only supports Bokeh version 2.4.3. If you get Bokeh errors, run: `pip install --force-reinstall --no-deps bokeh==2.4.3`
- Update Plotly version if needed
- Check browser compatibility
- Clear browser cache

**Performance Issues**
- Reduce data size for testing
- Use data sampling for large datasets
- Enable Streamlit caching where appropriate

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- **Streamlit** - Amazing framework for data apps
- **Plotly** - Interactive visualization library
- **Bokeh** - Python visualization library
- **OpenAI, Anthropic, Google** - AI/LLM providers
- **Ollama** - Local LLM runtime

## 📞 Support

For questions, issues, or suggestions:
1. Check the troubleshooting section
2. Review the code documentation
3. Create an issue in the repository
4. Refer to the official documentation of used libraries

---

**Happy Data Visualization! 📊✨**
