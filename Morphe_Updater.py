#!/usr/bin/env python3
# =========================================================
# MORPHE UPDATER ENGINE - GitHub API compatible
# Created by: GsmXteaM
# =========================================================

import os
import sys
import json
import subprocess
import time
import shutil
import hashlib
import random
import re
import webbrowser
from pathlib import Path

def setup():
    pkgs = {"requests": "requests", "rich": "rich"}
    for m, p in pkgs.items():
        try: 
            __import__(m)
        except ImportError:
            r = subprocess.run([sys.executable, "-m", "pip", "install", p])
            if r.returncode != 0:
                print(f"Gagal memasang {p}. Jalankan manual: pip install {p}")
                sys.exit(1)
    
    if shutil.which("aria2c") is None:
        try:
            subprocess.run(["pkg", "install", "aria2", "-y"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except:
            pass

setup()

import requests
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from rich import box
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeRemainingColumn, TransferSpeedColumn
from rich.align import Align
from rich.text import Text

console = Console()
CONFIG_FILE = "config.json"
CACHE_FILE = "cache.json"

ICE_CREAM_PALETTES = [
    {"name": "Strawberry", "p": "#FFB6C1", "s": "#FFF0F5", "a": "#FF1493"},
    {"name": "Mint", "p": "#98FB98", "s": "#F5FFFA", "a": "#2E8B57"},
    {"name": "Blueberry", "p": "#87CEFA", "s": "#F0F8FF", "a": "#1E90FF"},
    {"name": "Lemon", "p": "#F0E68C", "s": "#FFFACD", "a": "#FFD700"},
    {"name": "Grape", "p": "#DDA0DD", "s": "#F8F8FF", "a": "#9400D3"},
    {"name": "Pistachio", "p": "#93C572", "s": "#E9FFDB", "a": "#556B2F"},
    {"name": "Orange-Cream", "p": "#FFDAB9", "s": "#FFF5EE", "a": "#FF8C00"}
]

RGB_COLORS = [
    "#FF6B6B", "#FF8C42", "#FFD93D", "#6BCB77", "#4D96FF", "#9B59B6", "#FF6B9D", "#00CED1"
]

DONATION_URL = "https://wa.me/6285926412675"

def get_theme():
    return random.choice(ICE_CREAM_PALETTES)

def get_rgb_color(step):
    return RGB_COLORS[step % len(RGB_COLORS)]

def open_donation():
    """Buka link donasi di browser Android via termux-open-url"""
    url = DONATION_URL
    try:
        subprocess.run(['termux-open-url', url], check=True, timeout=5)
        console.print("\n[green]✓ Opening donation link in browser...[/green]")
        return True
    except (subprocess.SubprocessError, FileNotFoundError):
        try:
            webbrowser.open(url)
            console.print("\n[green]✓ Opening donation link in browser...[/green]")
            return True
        except:
            console.print(f"\n[yellow]⚠️ Cannot open browser automatically[/yellow]")
            console.print(f"[cyan]Please manually open: {url}[/cyan]")
            return False

# Changelog dalam 8 bahasa
CHANGELOG_TRANSLATIONS = {
    "1": {
        "title": "سجل تغييرات السكريبت",
        "changes": [
            "• واجهة ديناميكية بألوان الآيس كريم",
            "• شريط تقدم موحد لـ Aria2/Requests",
            "• دعم 8 لغات مختلفة",
            "• تثبيت تلقائي للمكتبات",
            "• التحقق من سلامة الملفات SHA256",
            "• اكتشاف تلقائي للتحديثات الجديدة"
        ]
    },
    "2": {
        "title": "脚本更新日志",
        "changes": [
            "• 冰淇淋动态主题切换",
            "• 统一的 Aria2/Requests 进度条",
            "• 支持8种语言",
            "• 自动安装依赖",
            "• SHA256 完整性验证",
            "• 自动检测新更新"
        ]
    },
    "3": {
        "title": "Script Changelog",
        "changes": [
            "• Ice Cream Dynamic Theme Switching",
            "• Unified Aria2/Requests Progress Bar",
            "• Multi-language 8 Languages",
            "• Auto-Dependency",
            "• Integrity Verification SHA256",
            "• Auto-detect new updates from GitHub"
        ]
    },
    "4": {
        "title": "Catatan Update Script",
        "changes": [
            "• Tema ice cream yang ganti-ganti",
            "• Progress bar Aria2/Requests yang kece",
            "• Support 8 bahasa",
            "• Auto install dependencies",
            "• Cek keaslian file pake SHA256",
            "• Auto detect update terbaru dari GitHub"
        ]
    },
    "5": {
        "title": "Log Perubahan Script",
        "changes": [
            "• Tema Dinamis Ice Cream",
            "• Progress Bar Terpadu Aria2/Requests",
            "• Multi-bahasa 8 Bahasa",
            "• Install Dependensi Otomatis",
            "• Verifikasi Integritas SHA256",
            "• Deteksi otomatis update baru dari GitHub"
        ]
    },
    "6": {
        "title": "スクリプト変更履歴",
        "changes": [
            "• アイスクリーム動的テーマ切り替え",
            "• 統一されたAria2/Requestsプログレスバー",
            "• 多言語対応 8言語",
            "• 自動依存関係インストール",
            "• SHA256整合性検証",
            "• GitHubからの新規更新を自動検出"
        ]
    },
    "7": {
        "title": "스크립트 변경 기록",
        "changes": [
            "• 아이스크림 다이나믹 테마 전환",
            "• 통합 Aria2/Requests 진행바",
            "• 다국어 지원 8개 언어",
            "• 자동 의존성 설치",
            "• SHA256 무결성 검증",
            "• GitHub에서 새 업데이트 자동 감지"
        ]
    },
    "8": {
        "title": "Log Perubahan Skrip",
        "changes": [
            "• Tema Dinamik Ais Krim",
            "• Bar Kemajuan Aria2/Requests Bersepadu",
            "• Pelbagai bahasa 8 Bahasa",
            "• Pemasangan Kebergantungan Auto",
            "• Pengesahan Integriti SHA256",
            "• Pengesanan automatik kemas kini baru dari GitHub"
        ]
    }
}

# DONATION MINI PANELS (untuk ditampilkan di atas tabel APK)
DONATION_MINI_PANELS = {
    "1": {  # Arabic
        "text": "💝 ادعم المودر — اكتب 'donate'"
    },
    "2": {  # Chinese
        "text": "💝 支持模组作者 — 输入 'donate'"
    },
    "3": {  # English
        "text": "💝 SUPPORT THE MODDER — Type 'donate'"
    },
    "4": {  # Indo Jaksel
        "text": "💝 SUPPORT THE MODDER — Ketik 'donate'"
    },
    "5": {  # Indonesia
        "text": "💝 DUKUNG MODDER — Ketik 'donate'"
    },
    "6": {  # Japanese
        "text": "💝 モッダーをサポート — 'donate'と入力"
    },
    "7": {  # Korean
        "text": "💝 모더 지원하기 — 'donate' 입력"
    },
    "8": {  # Malaysia
        "text": "💝 SOKONG MODDER — Taip 'donate'"
    }
}

LANG_DATA = {
    "1": {"name": "Arabic (العربية)", "data": {
        "title": "محدث مورفي", "by": "بواسطة", "target": "المستودع المستهدف", "t_head": "التعليمات",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 للـ REPOSITORIES الخاصة (PRIVATE MODE)[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. افتح: [underline]https://github.com/settings/tokens[/underline]\n2. اضغط: Generate new token (classic)\n3. حدد صلاحية 'repo' فقط\n4. اضغط Generate ثم انسخ الكود\n\n[bold green]✓ الصق الكود هنا للوصول إلى المستودعات الخاصة[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 للـ REPOSITORIES العامة (PUBLIC MODE)[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• اكتب 'skip' للمشاريع مفتوحة المصدر\n• لا تحتاج إلى رمز مميز\n\n[dim]⚠️ معدل الطلبات: 60 طلب/ساعة (public) vs 5000 طلب/ساعة (private)[/dim]",
        "skip": "اكتب 'skip' للعام، 'lang' لتغيير اللغة، أو 'donate' للتبرع، أو 'q' للخروج",
        "conn": "جاري الاتصال بـ GitHub API...", "fail": "الرمز غير صحيح!", "up": "أحدث إصدار بالفعل",
        "multi": "معلومة: استخدم الفاصلة لاختيار عدة معرفات (مثال: 1,3,4)",
        "ask_id": "اختر ID / 'all' / 'lang' / 'donate' للتبرع / 'q'", "more": "هل تريد الاستمرار؟", "bye": "إلى اللقاء!",
        "loc_info": "تم حفظ الملف في:", "done": "تم بنجاح!", "status": "الحالة", "dl": "جاري التحميل",
        "change": "ملاحظات الإصدار", "verify": "التحقق من سلامة الملف...", "s_change": "سجل تغييرات السكريبت"
    }},
    "2": {"name": "Chinese (中文)", "data": {
        "title": "MORPHE 更新器", "by": "作者", "target": "目标仓库", "t_head": "指南",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 私有仓库（PRIVATE MODE）[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. 访问: [underline]https://github.com/settings/tokens[/underline]\n2. 点击: Generate new token (classic)\n3. 选择 'repo' 权限（classic token）\n4. 生成令牌并复制\n\n[bold green]✓ 在此处粘贴代码以访问私有仓库[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 公开仓库（PUBLIC MODE）[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• 输入 'skip' 用于开源项目\n• 无需令牌\n\n[dim]⚠️ 速率限制：60次/小时（public）vs 5000次/小时（private）[/dim]",
        "skip": "输入 'skip' 公开、'lang' 切换语言、'donate' 捐赠、或 'q' 退出",
        "conn": "正在连接 GitHub API...", "fail": "令牌无效！", "up": "已是最新版本",
        "multi": "提示: 使用逗号选择多个 ID（例如: 1,3,4）",
        "ask_id": "选择 ID / 'all' / 'lang' / 'donate' 捐赠 / 'q'", "more": "继续下载其他文件吗？", "bye": "再见！",
        "loc_info": "文件保存至:", "done": "完成！", "status": "状态", "dl": "正在下载",
        "change": "更新日志", "verify": "正在验证文件完整性...", "s_change": "程序更新日志"
    }},
    "3": {"name": "English", "data": {
        "title": "MORPHE UPDATER", "by": "Created by", "target": "Target Repo", "t_head": "TUTORIAL",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 FOR PRIVATE REPOSITORIES (PRIVATE MODE)[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. Open: [underline]https://github.com/settings/tokens[/underline]\n2. Click: Generate new token (classic)\n3. Select the 'repo' scope (classic token)\n4. Click Generate & copy the code\n\n[bold green]✓ Paste the code here to access private repos[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 FOR PUBLIC REPOSITORIES (PUBLIC MODE)[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• Type 'skip' for open source projects\n• No token needed\n\n[dim]⚠️ Rate limit: 60 requests/hour (public) vs 5000 requests/hour (private)[/dim]\n\n[bold]💡 When to use PRIVATE MODE?[/bold]\n• Your own private repositories\n• Need higher rate limit (5000 req/hour)\n\n[bold]💡 When to use PUBLIC MODE?[/bold]\n• Public/open source repositories\n• Just want to try the script",
        "skip": "Type 'skip' for public, 'lang' for language, 'donate' to donate, or 'q' to exit",
        "conn": "Fetching public GitHub release (no token)...", "fail": "Invalid token!", "up": "ALREADY UP TO DATE",
        "multi": "Info: Use commas for multiple IDs (e.g., 1,3,4)",
        "ask_id": "Select ID / 'all' / 'lang' / 'donate' / 'q'", "more": "Continue with other files?", "bye": "Goodbye!",
        "loc_info": "Files saved at:", "done": "Completed!", "status": "Status", "dl": "Downloading",
        "change": "GitHub Changelog", "verify": "Verifying integrity...", "s_change": "Script Changelog"
    }},
    "4": {"name": "Indo Jaksel", "data": {
        "title": "MORPHE UPDATER", "by": "Dibuat ama", "target": "Target Repo", "t_head": "CARA PAKE",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 BUAT REPO PRIVAT (PRIVATE MODE)[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. Buka: [underline]https://github.com/settings/tokens[/underline]\n2. Klik: Generate new token (classic)\n3. Pilih scope 'repo' (classic token)\n4. Klik Generate & copy kodenya\n\n[bold green]✓ Paste kodenya disini buat akses repo privat[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 BUAT REPO PUBLIK (PUBLIC MODE)[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• Ketik 'skip' buat project open source\n• Ga perlu token\n\n[dim]⚠️ Rate limit: 60 request/jam (public) vs 5000 request/jam (private)[/dim]\n\n[bold]💡 Kapan pake PRIVATE MODE?[/bold]\n• Repo privat punya lu sendiri\n• Butuh rate limit lebih gede (5000/jam)\n\n[bold]💡 Kapan pake PUBLIC MODE?[/bold]\n• Repo publik/open source\n• Cuma mau nyoba script",
        "skip": "Type 'skip' buat public, 'lang' ganti bahasa, 'donate' donasi, atau 'q' cabut",
        "conn": "Mengambil rilis publik dari GitHub (tanpa token)...", "fail": "Token lu error, fix!", "up": "SUDAH PALING RECENT",
        "multi": "Info: Pick multiple ID pake koma (contoh: 1,3,4)",
        "ask_id": "Pilih ID / 'all' / 'lang' / 'donate' donasi / 'q'", "more": "Mau file lain?", "bye": "Done ya, bye!",
        "loc_info": "File saved at:", "done": "Selesai!", "status": "Status", "dl": "Lagi download",
        "change": "Update GitHub", "verify": "Cek integritas dulu...", "s_change": "Catatan Update Script"
    }},
    "5": {"name": "Indonesia", "data": {
        "title": "MORPHE UPDATER", "by": "Dibuat oleh", "target": "Repo Target", "t_head": "TUTORIAL",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 UNTUK REPOSITORI PRIVAT (PRIVATE MODE)[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. Buka: [underline]https://github.com/settings/tokens[/underline]\n2. Klik: Generate new token (classic)\n3. Pilih scope 'repo' (classic token)\n4. Klik Generate & salin kodenya\n\n[bold green]✓ Tempel kodenya di sini untuk akses repo privat[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 UNTUK REPOSITORI PUBLIK (PUBLIC MODE)[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• Ketik 'skip' untuk proyek open source\n• Tidak perlu token\n\n[dim]⚠️ Rate limit: 60 request/jam (public) vs 5000 request/jam (private)[/dim]\n\n[bold]💡 Kapan menggunakan PRIVATE MODE?[/bold]\n• Repo privat milik sendiri\n• Butuh rate limit lebih tinggi (5000/jam)\n\n[bold]💡 Kapan menggunakan PUBLIC MODE?[/bold]\n• Repo publik/open source\n• Hanya ingin mencoba script",
        "skip": "Ketik 'skip' untuk publik, 'lang' ganti bahasa, 'donate' donasi, atau 'q' keluar",
        "conn": "Mengambil rilis publik dari GitHub (tanpa token)...", "fail": "Token tidak valid!", "up": "VERSI SUDAH TERBARU",
        "multi": "Info: Gunakan koma untuk banyak ID (contoh: 1,3,4)",
        "ask_id": "Pilih ID / 'all' / 'lang' / 'donate' donasi / 'q'", "more": "Lanjut file lain?", "bye": "Sampai jumpa!",
        "loc_info": "File disimpan di:", "done": "Selesai!", "status": "Status", "dl": "Mengunduh",
        "change": "Catatan Rilis GitHub", "verify": "Memverifikasi integritas...", "s_change": "Log Perubahan Script"
    }},
    "6": {"name": "Japanese (日本語)", "data": {
        "title": "MORPHE アップデーター", "by": "作成者", "target": "ターゲットリポジトリ", "t_head": "チュートリアル",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 プライベートリポジトリ（PRIVATE MODE）[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. サイト: [underline]https://github.com/settings/tokens[/underline]\n2. 'Generate new token (classic)' をクリック\n3. 'repo' スコープを選択（classic token）\n4. トークンを生成してコピー\n\n[bold green]✓ プライベートリポジトリにアクセスするにはここに貼り付け[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 パブリックリポジトリ（PUBLIC MODE）[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• オープンソースプロジェクトは'skip'と入力\n• トークン不要\n\n[dim]⚠️ レート制限：60回/時間（public）vs 5000回/時間（private）[/dim]",
        "skip": "'skip' で公開、'lang' で言語変更、'donate' 寄付、または 'q' で終了",
        "conn": "GitHub APIに接続中...", "fail": "無効なトークンです！", "up": "最新の状態です",
        "multi": "情報: 複数のIDを選択する場合はカンマを使用（例: 1,3,4）",
        "ask_id": "ID選択 / 'all' / 'lang' / 'donate' 寄付 / 'q'", "more": "他のファイルを続けますか？", "bye": "さようなら！",
        "loc_info": "保存先:", "done": "完了しました！", "status": "ステータス", "dl": "ダウンロード中",
        "change": "GitHub 変更内容", "verify": "整合性を確認中...", "s_change": "スクリプト変更履歴"
    }},
    "7": {"name": "Korean (한국어)", "data": {
        "title": "MORPHE 업데이트 도구", "by": "제작자", "target": "대상 리포지토리", "t_head": "튜토리얼",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 비공개 저장소 (PRIVATE MODE)[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. 접속: [underline]https://github.com/settings/tokens[/underline]\n2. 'Generate new token (classic)' 클릭\n3. 'repo' 권한 선택 (classic token)\n4. 토큰을 생성한 뒤 복사\n\n[bold green]✓ 비공개 저장소 접근을 위해 여기에 붙여넣기[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 공개 저장소 (PUBLIC MODE)[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• 오픈소스 프로젝트는 'skip' 입력\n• 토큰 불필요\n\n[dim]⚠️ 속도 제한: 60회/시간 (public) vs 5000회/시간 (private)[/dim]",
        "skip": "'skip' 은 공개, 'lang' 은 언어 변경, 'donate' 는 기부, 'q' 는 종료",
        "conn": "GitHub API 연결 중...", "fail": "잘못된 토큰입니다!", "up": "이미 최신 상태입니다",
        "multi": "정보: 여러 ID는 쉼표로 구분 (예: 1,3,4)",
        "ask_id": "ID 선택 / 'all' / 'lang' / 'donate' 기부 / 'q'", "more": "계속하시겠습니까?", "bye": "안녕히 가세요!",
        "loc_info": "저장 위치:", "done": "완료되었습니다!", "status": "상태", "dl": "다운로드 중",
        "change": "GitHub 변경 사항", "verify": "무결성 확인 중...", "s_change": "스크립트 변경 기록"
    }},
    "8": {"name": "Malaysia", "data": {
        "title": "MORPHE UPDATER", "by": "Dibuat oleh", "target": "Repo Sasaran", "t_head": "TUTORIAL",
        "tutor": "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold yellow]📌 UNTUK REPOSITORI PRIVAT (PRIVATE MODE)[/bold yellow]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n1. Buka: [underline]https://github.com/settings/tokens[/underline]\n2. Klik: Bina token baharu (classic)\n3. Tandakan keizinan 'repo' sahaja\n4. Klik Bina & salin kod\n\n[bold green]✓ Tempel kod di sini untuk akses repo privat[/bold green]\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n[bold cyan]🌐 UNTUK REPOSITORI AWAM (PUBLIC MODE)[/bold cyan]\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n• Taip 'skip' untuk projek sumber terbuka\n• Tidak perlu token\n\n[dim]⚠️ Had kadar: 60 permintaan/jam (public) vs 5000 permintaan/jam (private)[/dim]",
        "skip": "Taip 'skip' untuk awam, 'lang' tukar bahasa, 'donate' derma, atau 'q' keluar",
        "conn": "Mengambil rilis publik dari GitHub (tanpa token)...", "fail": "Token tidak sah!", "up": "SUDAH TERKINI",
        "multi": "Info: Guna koma untuk pelbagai ID (contoh: 1,3,4)",
        "ask_id": "Pilih ID / 'all' / 'lang' / 'donate' derma / 'q'", "more": "Teruskan fail lain?", "bye": "Jumpa lagi!",
        "loc_info": "Fail disimpan di:", "done": "Selesai!", "status": "Status", "dl": "Memuat turun",
        "change": "Nota Rilis GitHub", "verify": "Mengesahkan integriti...", "s_change": "Log Perubahan Skrip"
    }}
}

def print_animated_banner(L, repo, T, color_step):
    ascii_lines = [
        r"  __  __  ____  _____  _____  _    _  ______ ",
        r" |  \/  |/ __ \|  __ \|  __ \| |  | ||  ____|",
        r" | \  / | |  | | |__) | |__) | |__| || |__   ",
        r" | |\/| | |  | |  _  /|  ___/|  __  ||  __|  ",
        r" | |  | | |__| | | \ \| |    | |  | || |____ ",
        r" |_|  |_|\____/|_|  \_\_|    |_|  |_||______|"
    ]
    
    for idx, line in enumerate(ascii_lines):
        color = get_rgb_color(color_step + idx)
        styled_line = Text(line, style=f"bold {color}")
        console.print(Align.center(styled_line))
    
    info = Text()
    info.append(f"{L['title']} ", style=f"bold {get_rgb_color(color_step + 10)}")
    info.append("v7.9\n", style=get_rgb_color(color_step + 11))
    info.append(f"{L['by']}:☆《GsmXteaM》☆\n", style=get_rgb_color(color_step + 12))
    info.append(f"{L['target']}: {repo}\n", style="dim")
    console.print(Align.center(info))
    
    separator = Text("═" * min(60, console.width), style=get_rgb_color(color_step + 13))
    console.print(Align.center(separator))

def verify_file(path):
    sha256_hash = hashlib.sha256()
    with open(path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def unified_download(url, target, token, size, L, T):
    if size > 0 and target.exists() and target.stat().st_size == size:
        return True
        
    if target.exists():
        target.unlink()
    
    aria2c = shutil.which("aria2c")
    download_complete = False
    
    with Progress(
        SpinnerColumn(spinner_name="dots"),
        TextColumn(f"[bold {T['p']}]{{task.description}}"),
        BarColumn(bar_width=30, complete_style=T['a']),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        TimeRemainingColumn(),
        TransferSpeedColumn(),
        console=console
    ) as prg:
        tid = prg.add_task(f"{L['dl']}", total=size)
        
        if aria2c:
            cmd = [aria2c, "-x", "16", "-s", "16", "-k", "1M", "-o", target.name, "-d", str(target.parent), url, "--quiet", "--console-log-level=error"]
            if token:
                cmd.append(f"--header=Authorization: Bearer {token}")
            
            try:
                proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                
                while proc.poll() is None:
                    if target.exists():
                        current_size = target.stat().st_size
                        prg.update(tid, completed=current_size)
                        
                    time.sleep(0.3)
                proc.wait()
                
                if size > 0 and target.exists() and target.stat().st_size == size:
                    prg.update(tid, completed=size)
                    download_complete = True
                    return True
                    
            except Exception as e:
                pass
        
        if not download_complete:
            headers = {"User-Agent": "morphe-updater", "Accept": "application/octet-stream"}
            if token:
                headers["Authorization"] = f"Bearer {token}"
            
            try:
                with requests.get(url, stream=True, headers=headers, timeout=30) as r:
                    r.raise_for_status()
                    with open(target, "wb") as f:
                        downloaded = 0
                        for chunk in r.iter_content(chunk_size=8192):
                            if chunk:
                                f.write(chunk)
                                downloaded += len(chunk)
                                prg.update(tid, completed=downloaded)
                    download_complete = True
                    return True
            except Exception as e:
                return False
    
    return download_complete

def load_json(path, default):
    if not os.path.exists(path):
        with open(path, "w") as f: 
            json.dump(default, f, indent=4)
        return default
    try:
        with open(path, "r") as f: 
            return json.load(f)
    except: 
        return default

def save_json(path, data):
    with open(path, "w") as f: 
        json.dump(data, f, indent=4)



def fetch_release_info(repo, token=None):
    """Fetch APK assets from GitHub releases, with HTML fallback if API assets are absent."""
    repo = str(repo or "SamuelAdmand/Morphe-automated-builds").strip().strip("/")
    if not repo or "/" not in repo:
        repo = "SamuelAdmand/Morphe-automated-builds"
    headers = {
        "User-Agent": "Mozilla/5.0 Morphe-Updater",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    api_url = f"https://api.github.com/repos/{repo}/releases?per_page=10"
    try:
        response = requests.get(api_url, headers=headers, timeout=25)
        if response.status_code != 200:
            try:
                payload = response.json()
                message = payload.get("message", response.text[:300])
            except (ValueError, AttributeError):
                message = response.text[:300]
            return None, response.status_code, str(message)

        releases = response.json()
        if not isinstance(releases, list):
            return None, 502, "GitHub API returned an unexpected release list."

        for release in releases:
            tag = str(release.get("tag_name") or "").strip()
            stamp = release.get("published_at") or release.get("created_at") or "latest"
            assets = []
            for asset in release.get("assets", []) or []:
                asset_name = str(asset.get("name") or "").strip()
                url = str(asset.get("browser_download_url") or "").strip()
                if asset_name.lower().endswith((".apk", ".zip")) and url:
                    try:
                        size = int(asset.get("size") or 0)
                    except (TypeError, ValueError):
                        size = 0
                    assets.append({
                        "name": asset_name, "url": url, "size": size,
                        "updated_at": asset.get("updated_at") or stamp,
                        "digest": str(asset.get("digest") or "").replace("sha256:", ""),
                        "browser_download_url": url,
                    })

            if not assets and tag:
                expanded_url = f"https://github.com/{repo}/releases/expanded_assets/{tag}"
                page = requests.get(expanded_url, headers={"User-Agent": headers["User-Agent"]}, timeout=25)
                if page.status_code == 200:
                    found = {}
                    pattern = r"href=['\"]([^'\"]+)['\"][^>]*>(.*?)</a>"
                    for href, label in re.findall(pattern, page.text, flags=re.IGNORECASE | re.DOTALL):
                        href = href.replace("&amp;", "&")
                        label = re.sub(r"<[^>]+>", "", label)
                        label = re.sub(r"\s+", " ", label).strip()
                        filename = href.rsplit("/", 1)[-1]
                        if filename.lower().endswith((".apk", ".zip")):
                            asset_name = filename
                        elif label.lower().endswith((".apk", ".zip")):
                            asset_name = label
                        else:
                            continue
                        if href.startswith("/"):
                            url = "https://github.com" + href
                        elif href.startswith("http"):
                            url = href
                        else:
                            continue
                        found[asset_name] = {
                            "name": asset_name, "url": url, "size": 0,
                            "updated_at": stamp, "browser_download_url": url,
                        }
                    assets = list(found.values())

            if assets:
                return {
                    "tag_name": tag or "latest",
                    "name": release.get("name") or "Morphe APKs",
                    "body": release.get("body") or "",
                    "assets": assets,
                    "published_at": stamp,
                }, 200, "OK (GitHub release assets)"

        return None, 404, "GitHub releases were found, but APK assets could not be parsed from API or release page."
    except requests.RequestException as exc:
        return None, 0, str(exc)
    except (ValueError, TypeError, AttributeError) as exc:
        return None, 502, f"Invalid GitHub API response: {exc}"


def select_language(cfg, color_step):
    while True:
        T = get_theme()
        os.system('clear')
        print_animated_banner({"title": "", "by": "", "target": ""}, "", T, color_step)
        color_step += 1
        
        table = Table(
            title="🌐 SELECT YOUR LANGUAGE", 
            title_justify="center",
            box=box.ROUNDED, 
            style=T['p'],
            header_style=f"bold {T['a']}",
            border_style=T['p'],
            show_header=True,
            show_edge=True,
            padding=(0, 2)
        )
        
        table.add_column("No", justify="center", style=T['a'], width=6)
        table.add_column("Language", justify="center", style=T['s'], width=35)
        table.add_column("Code", justify="center", style="dim", width=8)
        
        language_codes = {
            "1": "🇸🇦 AR",
            "2": "🇨🇳 CN",
            "3": "🇬🇧 EN",
            "4": "🇮🇩 JK",
            "5": "🇮🇩 ID",
            "6": "🇯🇵 JP",
            "7": "🇰🇷 KR",
            "8": "🇲🇾 MY"
        }
        
        for k, v in LANG_DATA.items():
            table.add_row(k, v["name"], language_codes.get(k, "-"))
        
        console.print(Align.center(table))
        
        console.print(Align.center(Text("═" * 50, style="dim")))
        
        info_panel = Panel(
            "[bold cyan]⚡ AUTO-DETECT UPDATE FEATURE[/bold cyan]\n\n"
            "• Script compares APK versions on GitHub with local cache\n"
            "• If new version found → automatically downloads\n"
            "• If same version → skips (no re-download)\n\n"
            "[bold yellow]📁 CONFIG FILES EXPLANATION:[/bold yellow]\n"
            "• [bold]config.json[/bold] → Stores your settings (token, language, repo)\n"
            "• [bold]cache.json[/bold] → Stores downloaded APK info (hash, date)\n\n"
            "[bold green]📂 DOWNLOAD LOCATION:[/bold green]\n"
            "• Files saved to: [bold]Morphe Downloads/[/bold] folder\n"
            "• Location: Same directory as this script\n\n"
            "[dim]💡 Tip: Delete cache.json to force re-download all files[/dim]\n"
            "[dim]💡 Tip: Delete config.json to reset all settings[/dim]",
            title="📢 HOW IT WORKS",
            border_style="green",
            box=box.ROUNDED
        )
        console.print(Align.center(info_panel))
        
        donate_panel = Panel(
            Align.center(Text.from_markup(
            "[bold yellow]💝 SUPPORT THE MODDER 💝[/bold yellow]\n\n"
            "• Buy me a coffee or just a little donation\n"
            "• Your support keeps this project alive!\n\n"
            f"[bold cyan]💳 Klik[/bold cyan] [bold cyan underline link={DONATION_URL}]SEDEKAH[/bold cyan underline link]\n\n"
            "[dim]✨ Type 'donate' in your browser ✨[/dim]", justify="center")),
            title="☕ GSMXTEAM ☕",
            border_style="yellow",
            box=box.ROUNDED
        )
        console.print(Align.center(donate_panel))
        
        console.print(Align.center(Text("\n" + "=" * 50, style="dim")))
        choice = Prompt.ask(
            f"\n[bold {T['p']}]➜[/] Choose Language [bold {T['p']}]1-8[/] or type [bold yellow]'donate' to SUPPORT[/bold yellow]",
            show_default=False
        ).strip().lower()
        
        if choice == 'donate':
            open_donation()
            time.sleep(3)
            continue
        
        if choice in LANG_DATA:
            cfg["lang_choice"] = choice
            save_json(CONFIG_FILE, cfg)
            return LANG_DATA[choice]["data"], color_step

APK_SOURCES = [
    ("SamuelAdmand/Morphe-automated-builds", "Gboard, Instagram, Reddit, dll"),
    ("peternmuller/revanced-morphe-builder", "YouTube & YT Music APK + modul"),
    ("nullcpy/rvb", "TikTok & lainnya"),
    ("MANCrimSon/YouTube-ReVanced-Extended", "YouTube & YT Music Morphe/RVX"),
    ("monsivamon/morpheapp-apk", "YouTube & YT Music Morphe"),
    ("j-hc/revanced-magisk-module", "APK & modul ReVanced/Morphe"),
]


def select_repo(cfg, L, color_step):
    while True:
        T = get_theme()
        os.system('clear')
        print_animated_banner(L, cfg.get("repo", ""), T, color_step)
        color_step += 1
        table = Table(title="📦 PILIH SUMBER APK", title_justify="center",
                      box=box.ROUNDED, border_style=T['p'],
                      header_style=f"bold {T['a']}", padding=(0, 2))
        table.add_column("No", justify="center", style=T['a'], width=6)
        table.add_column("Repository", style=T['s'])
        table.add_column("Isi", style="dim")
        for i, (repo, desc) in enumerate(APK_SOURCES, 1):
            mark = " ✓" if cfg.get("repo") == repo else ""
            table.add_row(str(i), repo + mark, desc)
        console.print(Align.center(table))
        choice = Prompt.ask(
            f"\n[bold {T['p']}]➜[/] Pilih sumber [bold {T['p']}]1-{len(APK_SOURCES)}[/] (Enter = refresh)",
            show_default=False).strip().lower()
        if not choice:
            continue
        if choice == 'q':
            return None, color_step
        if choice.isdigit() and 1 <= int(choice) <= len(APK_SOURCES):
            cfg["repo"] = APK_SOURCES[int(choice) - 1][0]
            save_json(CONFIG_FILE, cfg)
            return cfg["repo"], color_step


def main():
    color_step = 0
    while True:
        T = get_theme()
        os.system('clear')
        cfg = load_json(CONFIG_FILE, {"repo": "SamuelAdmand/Morphe-automated-builds", "github_token": "", "lang_choice": None})

        if cfg.get("repo") not in [r for r, _ in APK_SOURCES]:
            cfg["repo"] = APK_SOURCES[0][0]
            save_json(CONFIG_FILE, cfg)
        
        if cfg.get("lang_choice") not in LANG_DATA or cfg.get("lang_choice") is None: 
            L, color_step = select_language(cfg, color_step)
        else: 
            L = LANG_DATA[cfg["lang_choice"]]["data"]

        full_repo, color_step = select_repo(cfg, L, color_step)
        if not full_repo:
            return
        rel, token = None, ""
        mode_indicator = ""

        while True:
            T = get_theme()
            os.system('clear')
            print_animated_banner(L, full_repo.split('/')[0], T, color_step)
            color_step += 1
            saved_token = str(
                cfg.get("github_token")
                or cfg.get("token")
                or cfg.get("gitlab_token")
                or cfg.get("api_token")
                or ""
            ).strip()
            
            if not saved_token:
                console.print(Panel(L["tutor"], title=f" {L['t_head']} ", border_style=T['p'], title_align="center"))
                console.print(Align.center(f"[dim]{L['skip']}[/dim]"))
                console.print(Align.center("[dim]💝 Type 'donate'[/dim]"))
                
                user_input = Prompt.ask(f"[bold {T['p']}]»[/] Token (opsional; ketik skip untuk publik)", password=False).strip()
                
                if not user_input:
                    break  # Enter kosong: refresh banner

                # Token GitHub harus berupa nilai token saja, bukan URL atau awalan "Bearer ".
                if user_input.startswith(("http://", "https://")) or user_input.lower().startswith("bearer "):
                    console.print("[red]Masukkan token saja, tanpa URL dan tanpa awalan 'Bearer '.[/red]")
                    time.sleep(2)
                    continue

                if user_input.lower() == 'q': 
                    return
                if user_input.lower() == 'donate':
                    open_donation()
                    time.sleep(3)
                    continue
                if user_input.lower() == 'lang':
                    cfg["lang_choice"] = None
                    save_json(CONFIG_FILE, cfg)
                    break 
                
                if user_input.lower() == 'skip':
                    mode_indicator = f"[bold #000000 ON {T['p']}] PUBLIC [/]"
                    with console.status(f"[bold {T['p']}]{L['conn']}"):
                        rel, status_code, message = fetch_release_info(full_repo)
                        if rel:
                            token = ""
                            break
                        console.print(f"[red]GitHub API HTTP {status_code}: {message}[/red]")
                        time.sleep(3)
                else:
                    with console.status(f"[bold {T['p']}]{L['conn']}"):
                        rel, status_code, message = fetch_release_info(full_repo, user_input)
                        if rel:
                            cfg["github_token"] = user_input
                            save_json(CONFIG_FILE, cfg)
                            token = user_input
                            mode_indicator = f"[bold #000000 ON {T['p']}] PRIVATE [/]"
                            break
                        elif status_code == 401:
                            console.print("[red]GitHub API menolak token (401). Periksa token.[/red]")
                            time.sleep(2)
                        elif status_code == 403:
                            console.print(f"[yellow]Akses/rate limit ditolak (403): {message}[/yellow]")
                            time.sleep(2)
                        else:
                            console.print(f"[yellow]GitHub API HTTP {status_code}: {message}[/yellow]")
                            time.sleep(3)
            else:
                token = saved_token
                mode_indicator = f"[bold #000000 ON {T['p']}] PRIVATE [/]"
                with console.status(f"[bold {T['p']}]{L['conn']}"):
                    rel, status_code, message = fetch_release_info(full_repo, token)
                    if rel:
                        break
                    elif status_code == 401:
                        cfg["github_token"] = ""
                        save_json(CONFIG_FILE, cfg)
                        console.print("[red]Token GitHub tersimpan ditolak (401). Silakan masukkan token baru.[/red]")
                        time.sleep(2)
                        break
                    elif status_code == 403:
                        console.print(f"[yellow]Akses/rate limit ditolak (403): {message}[/yellow]")
                        time.sleep(3)
                        break
                    else:
                        console.print(f"[yellow]GitHub API HTTP {status_code}: {message}[/yellow]")
                        time.sleep(3)
                        break

        if cfg.get("lang_choice") is None: 
            continue 
        if not rel: 
            console.print("[red]Failed to get release info[/red]")
            time.sleep(2)
            continue

        while True:
            T = get_theme()
            os.system('clear')
            print_animated_banner(L, full_repo.split('/')[0], T, color_step)
            color_step += 1
            cache = load_json(CACHE_FILE, {})
            assets = [a for a in rel.get("assets", []) if a["name"].lower().endswith((".apk", ".zip"))]
            updates = [a for a in assets if cache.get(f"{full_repo}/{a['name']}", cache.get(a["name"], {})).get("updated_at") != a["updated_at"]]

            if not updates:
                console.print(Panel(f"{mode_indicator}\n\n[bold {T['p']}]✓ {L['up']}[/]", border_style=T['p'], expand=False))
                console.print(f"\n[dim]x = kembali  •  lang = bahasa  •  donate = donasi  •  q = keluar  •  Enter = refresh[/dim]")
                user_choice = Prompt.ask(f"[bold {T['p']}]»[/] Pilih").strip().lower()
                if not user_choice:
                    continue  # Enter kosong: refresh banner
                if user_choice == 'x':
                    break  # X: kembali ke menu multi-repo
                elif user_choice == 'lang':
                    cfg["lang_choice"] = None
                    save_json(CONFIG_FILE, cfg)
                    break
                elif user_choice == 'donate':
                    open_donation()
                    time.sleep(3)
                    continue
                elif user_choice == 'q':
                    return
                break

            current_lang = cfg["lang_choice"]
            changelog = CHANGELOG_TRANSLATIONS.get(current_lang, CHANGELOG_TRANSLATIONS["3"])
            changelog_text = "\n".join(changelog["changes"])
            console.print(Panel(changelog_text, title=f" {changelog['title']} ", border_style=T['p'], box=box.ROUNDED))
            
            if rel.get("body"):
                body_text = rel["body"][:300] + ("..." if len(rel["body"]) > 300 else "")
                console.print(Panel(body_text, title=f" {L['change']} ({rel['tag_name']}) ", border_style=T['a'], box=box.ROUNDED))

            # PANEL DONASI MINI DI ATAS TABEL (MULTI BAHASA)
            mini_panel_text = DONATION_MINI_PANELS.get(current_lang, DONATION_MINI_PANELS["3"])["text"]
            donate_mini = Panel(
                f"[bold yellow]{mini_panel_text}[/bold yellow]\n"
                f"[dim]💳 Klik[/dim] [bold cyan underline link={DONATION_URL}]SEDEKAH[/bold cyan underline link]",
                border_style="yellow",
                box=box.ROUNDED,
                padding=(0, 1)
            )
            console.print(donate_mini)

            table = Table(box=box.ROUNDED, border_style=T['p'], expand=True)
            table.add_column("ID", justify="center", style=T['a'], width=5)
            table.add_column("File (APK / Modul ZIP)", style=T['s'], no_wrap=False)
            table.add_column("Date", justify="center", style=T['p'], width=11)
            table.add_column("Size", justify="right", style=T['s'], width=9)

            updates = ([a for a in updates if a['name'].lower().endswith('.apk')]
                       + [a for a in updates if a['name'].lower().endswith('.zip')])
            shown_apk = shown_zip = False
            for i, a in enumerate(updates, 1):
                size_mb = a['size']/1024/1024
                if a['name'].lower().endswith('.apk') and not shown_apk:
                    table.add_row("", "[bold green]— APK —[/bold green]", "", "")
                    shown_apk = True
                if a['name'].lower().endswith('.zip') and not shown_zip:
                    table.add_row("", "[bold cyan]— MODUL ZIP —[/bold cyan]", "", "")
                    shown_zip = True
                table.add_row(str(i), a['name'], a['updated_at'][:10], f"{size_mb:.1f} MB")
            
            console.print(f"\n[bold {T['p']}]{L['status']}:[/] {mode_indicator}")
            console.print(table)
            console.print(f"\n[bold {T['p']}]» [dim]{L['multi']}[/dim]")
            
            console.print(f"\n[dim]ID = unduh  •  all = semua  •  x = kembali  •  lang = bahasa  •  donate = donasi  •  q = keluar  •  Enter = refresh[/dim]")
            choice = Prompt.ask(f"[bold {T['p']}]»[/] Pilih").strip().lower()
            if not choice:
                continue  # Enter kosong: refresh banner
            if choice == 'x':
                break  # X: kembali ke menu multi-repo
            if choice == 'q':
                return
            if choice == 'lang':
                cfg["lang_choice"] = None
                save_json(CONFIG_FILE, cfg)
                break
            if choice == 'donate':
                open_donation()
                time.sleep(3)
                continue
            
            try:
                if choice == 'all':
                    selected = updates
                else:
                    picked = []
                    for i in choice.split(","):
                        i = i.strip()
                        if not i:
                            continue
                        n = int(i)
                        if not 1 <= n <= len(updates):
                            raise IndexError(n)
                        if updates[n-1] not in picked:
                            picked.append(updates[n-1])
                    selected = picked
            except (ValueError, IndexError):
                console.print("[red]Invalid selection![/red]")
                time.sleep(2)
                continue

            dl_folder = Path("Morphe Downloads")
            dl_folder.mkdir(exist_ok=True)

            for a in selected:
                target = dl_folder / a["name"]
                
                console.print(f"\n[bold]Downloading: {a['name']}[/bold]")
                
                if a["size"] > 0 and target.exists() and target.stat().st_size == a["size"]:
                    console.print(f"[yellow]✓ File exists, verifying...[/yellow]")
                    with console.status(f"[bold {T['p']}]{L['verify']}"):
                        h = verify_file(target)
                    if a.get("digest") and h != a["digest"]:
                        console.print(f"[red]✗ SHA256 tidak cocok: {a['name']}[/red]")
                        target.unlink()
                        continue
                    cache[f"{full_repo}/{a['name']}"] = {"updated_at": a["updated_at"], "hash": h}
                    save_json(CACHE_FILE, cache)
                    console.print(f"[green]✓ {a['name']} (cached)[/green]")
                    continue
                
                try:
                    success = unified_download(a["url"], target, token, a["size"], L, T)
                    
                    if success and target.exists() and (a["size"] <= 0 or target.stat().st_size == a["size"]):
                        with console.status(f"[bold {T['p']}]{L['verify']}"):
                            h = verify_file(target)
                        if a.get("digest") and h != a["digest"]:
                            console.print(f"[red]✗ SHA256 tidak cocok: {a['name']}[/red]")
                            target.unlink()
                            continue
                        cache[f"{full_repo}/{a['name']}"] = {"updated_at": a["updated_at"], "hash": h}
                        save_json(CACHE_FILE, cache)
                        console.print(f"[green]✓ {a['name']}[/green]")
                    else:
                        console.print(f"[red]✗ Failed: {a['name']}[/red]")
                        if target.exists():
                            target.unlink()
                except Exception as e:
                    console.print(f"[red]✗ Error: {a['name']}[/red]")
                    continue

            console.print(f"\n[bold {T['p']}]✓ {L['done']}[/]\n[dim]{L['loc_info']}[/] {dl_folder.absolute()}\n")
            
            Prompt.ask(f"[bold {T['p']}]»[/] Enter untuk kembali ke pilihan sumber APK", show_default=False)
            break  # selesai tindakan: kembali ke menu multi-repo

if __name__ == "__main__":
    try: 
        main()
    except KeyboardInterrupt: 
        console.print("\n[yellow]Bye![/yellow]")
