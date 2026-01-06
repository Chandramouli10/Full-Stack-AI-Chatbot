import { Component, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-chat',
  imports: [CommonModule, FormsModule],
  templateUrl: './chat.html',
  styleUrl: './chat.scss',
})
export class Chat {
  userInput = '';
  messages: { sender: string; text: string }[] = [];
  isLoading = signal<boolean>(false);

  private apiUrl = 'http://localhost:5000/chat';

  constructor(private http: HttpClient) {}

  sendMessage() {
    if (!this.userInput.trim()) return;

    // Push user message
    this.messages.push({ sender: 'You', text: this.userInput });

    const payload = { message: this.userInput };
    this.userInput = '';
    this.isLoading.set(true);

    this.http.post<any>(this.apiUrl, payload).subscribe({
      next: (res) => {
        this.messages.push({ sender: 'Bot', text: res.reply });
        this.isLoading.set(false);
      },
      error: () => {
        this.messages.push({
          sender: 'Bot',
          text: '⚠️ Server error. Please try again.',
        });
        this.isLoading.set(false);
      },
    });
  }
}
