# Taiwan YouBike 2.0 Agent (adk-tw-youbike)

This is a **Google ADK Agent** designed to help users find YouBike 2.0 stations and check bike availability in Taipei.
本專案為基於 Google ADK 開發的 AI 代理人，旨在協助使用者查詢台北市 YouBike 2.0 站點與車輛狀況。

## 🌟 Features / 功能
*   **Search Stations**: Find stations by name or keyword (e.g., "Taipei 101").
    *   **站點搜尋**：透過關鍵字查詢站點（如：「台北 101」）。
*   **Real-time Status**: Get available bikes (sbi) and empty spaces (bemp).
    *   **即時狀態**：取得目前可借車輛數與可還空位數。
*   **Smart Advice**: Warns if bikes are running low.
    *   **貼心提醒**：若車輛不足會發出提醒。

## 🛠 Tech Stack / 技術棧
*   **SDK**: `google-adk`
*   **Model**: Gemini 2.5 Flash
*   **Data Source**: Taipei City Open Data (YouBike 2.0 API)

## 🚀 Getting Started / 快速開始

### Prerequisites / 前置需求
*   Docker
*   Google Cloud API Key (Gemini)

### Setup / 設定
1.  Clone the repository.
2.  Create a `.env` file:
    ```bash
    GOOGLE_API_KEY=your_api_key_here
    ```

### Run via Docker / 使用 Docker 執行
```bash
make build
make run
```
Access the Web UI at `http://localhost:8000`.

### Local Development / 本機開發
```bash
pip install -r requirements.txt
adk web tw_youbike --port 8000
```

## 📂 Structure / 專案結構
*   `tw_youbike/`: Source code package
*   `tw_youbike/tools.py`: API interaction logic
*   `tw_youbike/agent.py`: Agent definition
*   `Dockerfile`: Container configuration

## 📜 License
MIT
