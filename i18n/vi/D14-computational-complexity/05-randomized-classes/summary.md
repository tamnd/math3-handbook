---
title: "Tóm tắt"
source: content/D14-computational-complexity/05-randomized-classes/summary.md
source_hash: "89f290f7"
translator: agent
reviewed_by: ""
---

- Nếu $AB \neq C$, thì một vectơ $r \in \{0, 1\}^n$ có phân phối đều cho $A(Br) \neq Cr$ với xác suất ít nhất là $\frac12$ (@prop:bppr-freivalds).
- Ta có $\mathrm{ZPP} = \mathrm{RP} \cap \mathrm{coRP}$. Đây cũng là các tập mà một máy không có sai số quyết định trong thời gian trung bình đa thức (@prop:bppr-zpp). Các lớp $\mathrm{NP}$ và $\mathrm{BPP}$ nằm trong $\mathrm{PP}$, và $\mathrm{PP} \subseteq \mathrm{PSPACE}$ (@prop:bppr-pp).
- Cho $c, d \geq 1$. Nếu xác suất sai trên các đầu vào có độ dài $n \geq 2$ không vượt quá $\frac12 - n^{-c}$, thì câu trả lời của đa số trong $n^{2c + d}$ lần chạy độc lập là sai với xác suất nhỏ hơn $2^{-n^d}$ (@thm:bppr-amplification).
- Ta có $\mathrm{PIT} \in \mathrm{coRP}$: một điểm ngẫu nhiên và một môđun ngẫu nhiên phát hiện một đa thức khác $0$ (@thm:bppr-pit).
- Ta có $\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p$ (@thm:bppr-sigma-two). Vậy $\mathrm{P} = \mathrm{NP}$ kéo theo $\mathrm{BPP} = \mathrm{P}$ (@cor:bppr-p-np).
- Trong một đồ thị $d$-chính quy có $n$ đỉnh, một hành trình gồm $t$ bước ở tại mỗi đỉnh với một xác suất lệch khỏi $\frac1n$ không quá $(\lambda(G)/d)^t$ (@lem:bppr-converge). Nếu đồ thị liên thông và có một khuyên, thì $\lambda(G)/d \leq 1 - \frac{1}{dn^2}$ (@lem:bppr-walk-gap).
- Ta có $\mathrm{UPATH} \in \mathrm{RL}$ (@thm:bppr-walk), và $\mathrm{UPATH} \in \mathrm{L}$ theo định lý Reingold, mà chúng tôi không chứng minh (@thm:bppr-reingold).
- Cho $G$ là một đồ thị $d$-chính quy có $n$ đỉnh, và đặt $\lambda = \lambda(G)$. Khi đó $e(S, T)$ lệch khỏi $\frac{d |S| |T|}{n}$ không quá $\lambda \sqrt{|S| \, |T|}$ (@lem:bppr-mixing). Nếu $0 < |S| \leq \frac n2$, thì có ít nhất $\frac{d - \lambda}{2} |S|$ cạnh đi ra khỏi $S$ (@cor:bppr-edge-expansion).
- Đồ thị Gabber-Galil $G_n$ là $8$-chính quy với $n^2$ đỉnh, và $\lambda(G_n) \leq 5 \sqrt 2$ với mỗi $n \geq 1$ (@thm:bppr-gabber-galil). Vậy với mỗi $N \geq 1$ có một đồ thị $32$-chính quy có $N$ đỉnh và $\lambda \leq 24 + 5 \sqrt 2$, tính được trong thời gian đa thức theo $N$ (@cor:bppr-expander-every-size).
- Một tập trong $\mathrm{BPP}$ hoặc $\mathrm{PP}$ có một máy tung không quá $c \log n + c$ đồng xu, với một số nguyên $c \geq 1$, thì thuộc $\mathrm{P}$ (@prop:bppr-log-coins).
- Một phép kiểm tra cho $\mathrm{PIT}$ trong $\mathrm{NTIME}(2^{n^\varepsilon})$ với mỗi $\varepsilon > 0$ sẽ cho một cận dưới đối với các mạch mà hiện nay chưa ai biết (@thm:bppr-kabanets-impagliazzo).
- Cho $G$ là một đồ thị $d$-chính quy liên thông có $n \geq 2$ đỉnh và ít nhất một khuyên, và cho $0 < \varepsilon < \frac12$. Khi đó $t_{\mathrm{mix}}(\varepsilon) \leq \bigl\lceil d n^2 \ln \frac{\sqrt n}{2 \varepsilon} \bigr\rceil$ (@prop:bppr-mixing-time).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Pr[M(x) \text{ chấp nhận}]$ | tỉ lệ các từ gồm các kết quả tung mà với các từ đó $M$ chấp nhận $x$ | @sec:bppr-classes |
| $\mathrm{RP}$, $\mathrm{coRP}$ | các tập mà một máy có đồng xu trong thời gian đa thức chấp nhận mỗi từ thuộc tập với xác suất ít nhất là $\frac12$ và không chấp nhận từ nào khác, và các phần bù của những tập trong $\mathrm{RP}$ | @sec:bppr-classes |
| $\mathrm{BPP}$, $\mathrm{ZPP}$ | xác suất sai không vượt quá $\frac13$; không có sai số nhưng có câu trả lời “?” | @sec:bppr-classes |
| $\mathrm{PP}$ | các tập gồm những từ mà một máy có đồng xu chấp nhận trong thời gian đa thức với xác suất lớn hơn $\frac12$ | @sec:bppr-classes |
| $\mathrm{prBPP}$ | các bài toán có hứa hẹn có một máy như với $\mathrm{BPP}$ | @sec:bppr-amplify |
| $\mathrm{PIT}$ | các mạch số học tính đa thức $0$ | @sec:bppr-identity |
| $S \oplus u$ | các từ $r \oplus u$ với $r \in S$ | @sec:bppr-sigma-two |
| $\lambda(G)$ | giá trị tuyệt đối lớn nhất của một trị riêng của $G$ khác với trị riêng thứ nhất | @sec:bppr-walks |
| $\mathrm{RL}$, $\mathrm{UPATH}$ | lớp $\mathrm{RP}$ với không gian lôgarit, và bài toán đường đi trong đồ thị vô hướng | @sec:bppr-walks |
| $e(S, T)$ | số cạnh từ $S$ tới $T$ | @sec:bppr-expanders |
| $G_n$ | đồ thị Gabber-Galil trên các cặp theo modulo $n$ | @sec:bppr-gabber-galil |
