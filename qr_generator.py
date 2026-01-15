import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import qrcode
import os
from datetime import datetime


class QRCodeGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ QR 코드 생성기 ✨")
        self.root.geometry("700x850")
        self.root.resizable(False, False)
        
        # 배경색 설정
        self.root.configure(bg="#F0F4FF")
        
        # 메인 프레임
        main_frame = tk.Frame(root, bg="#F0F4FF")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # 상단 헤더 영역 (그라데이션 효과를 위한 프레임)
        header_frame = tk.Frame(main_frame, bg="#6366F1", height=80)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        
        # 제목
        title_label = tk.Label(
            header_frame, 
            text="🎨 QR 코드 생성기", 
            font=("Arial", 26, "bold"),
            bg="#6366F1",
            fg="white"
        )
        title_label.pack(pady=15)
        
        subtitle_label = tk.Label(
            header_frame,
            text="링크를 QR 코드로 변환해보세요!",
            font=("Arial", 11),
            bg="#6366F1",
            fg="#E0E7FF"
        )
        subtitle_label.pack(pady=(0, 10))
        
        # 컨텐츠 프레임
        content_frame = tk.Frame(main_frame, bg="#F0F4FF")
        content_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # 입력 섹션
        input_section = tk.LabelFrame(
            content_frame,
            text="📝 링크 입력",
            font=("Arial", 12, "bold"),
            bg="#F0F4FF",
            fg="#4F46E5",
            padx=15,
            pady=15,
            relief=tk.FLAT,
            borderwidth=2
        )
        input_section.pack(fill=tk.X, pady=(0, 20))
        
        # URL 입력 필드
        url_label = tk.Label(
            input_section,
            text="URL 또는 텍스트를 입력하세요:",
            font=("Arial", 10, "bold"),
            bg="#F0F4FF",
            fg="#1F2937"
        )
        url_label.pack(anchor=tk.W, pady=(0, 8))
        
        self.url_entry = tk.Entry(
            input_section,
            width=50,
            font=("Arial", 11),
            relief=tk.FLAT,
            bd=0,
            bg="white",
            fg="#1F2937"
        )
        self.url_entry.pack(fill=tk.X, ipady=10)
        
        # 생성 버튼
        generate_btn = tk.Button(
            content_frame,
            text="✨ QR 코드 생성 ✨",
            command=self.generate_qr,
            font=("Arial", 12, "bold"),
            bg="#6366F1",
            fg="white",
            padx=20,
            pady=12,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#4F46E5",
            activeforeground="white"
        )
        generate_btn.pack(fill=tk.X, pady=(0, 25))
        
        # QR 코드 표시 섹션
        qr_section = tk.LabelFrame(
            content_frame,
            text="🎯 생성된 QR 코드",
            font=("Arial", 12, "bold"),
            bg="#F0F4FF",
            fg="#4F46E5",
            padx=15,
            pady=15,
            relief=tk.FLAT,
            borderwidth=2
        )
        qr_section.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # 이미지 표시 프레임
        self.image_frame = tk.Frame(
            qr_section,
            bg="white",
            relief=tk.FLAT,
            bd=1,
            highlightthickness=2,
            highlightcolor="#E5E7EB",
            highlightbackground="#E5E7EB"
        )
        self.image_frame.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)
        
        self.image_label = tk.Label(
            self.image_frame,
            text="🔲 여기에 QR 코드가 나타나요!",
            font=("Arial", 12),
            bg="white",
            fg="#9CA3AF"
        )
        self.image_label.pack(expand=True, fill=tk.BOTH)
        
        # 하단 버튼 섹션
        button_frame = tk.Frame(content_frame, bg="#F0F4FF")
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        # 저장 버튼
        save_btn = tk.Button(
            button_frame,
            text="💾 저장하기",
            command=self.save_qr,
            font=("Arial", 11, "bold"),
            bg="#10B981",
            fg="white",
            padx=15,
            pady=10,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#059669",
            activeforeground="white"
        )
        save_btn.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)
        
        # 초기화 버튼
        reset_btn = tk.Button(
            button_frame,
            text="🔄 초기화",
            command=self.reset,
            font=("Arial", 11, "bold"),
            bg="#F59E0B",
            fg="white",
            padx=15,
            pady=10,
            relief=tk.FLAT,
            cursor="hand2",
            activebackground="#D97706",
            activeforeground="white"
        )
        reset_btn.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.current_qr_image = None
        self.current_url = None
        
    def generate_qr(self):
        url = self.url_entry.get().strip()
        
        if not url:
            messagebox.showwarning("경고", "URL을 입력하세요!")
            return
        
        try:
            # QR 코드 생성
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            # 이미지 생성
            self.current_qr_image = qr.make_image(fill_color="black", back_color="white")
            self.current_url = url
            
            # 표시용 크기 조정
            display_image = self.current_qr_image.resize((300, 300), Image.Resampling.LANCZOS)
            photo_image = ImageTk.PhotoImage(display_image)
            
            # 레이블 업데이트
            self.image_label.config(image=photo_image, text="")
            self.image_label.image = photo_image
            
            messagebox.showinfo("성공", "QR 코드가 생성되었습니다!")
            
        except Exception as e:
            messagebox.showerror("오류", f"QR 코드 생성 실패: {str(e)}")
    
    def save_qr(self):
        if self.current_qr_image is None:
            messagebox.showwarning("경고", "먼저 QR 코드를 생성하세요!")
            return
        
        try:
            # 파일 저장 다이얼로그
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG 파일", "*.png"), ("JPEG 파일", "*.jpg"), ("모든 파일", "*.*")],
                initialfile=f"qrcode_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            )
            
            if file_path:
                self.current_qr_image.save(file_path)
                messagebox.showinfo("성공", f"QR 코드가 저장되었습니다!\n{file_path}")
                
        except Exception as e:
            messagebox.showerror("오류", f"파일 저장 실패: {str(e)}")
    
    def reset(self):
        self.url_entry.delete(0, tk.END)
        self.image_label.config(image="", text="여기에 QR 코드가 표시됩니다", foreground="gray")
        self.image_label.image = None
        self.current_qr_image = None
        self.current_url = None


if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeGeneratorApp(root)
    root.mainloop()
