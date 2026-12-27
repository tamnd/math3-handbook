---
title: "Tóm tắt"
source: content/D14-computational-complexity/08-quantum/summary.md
source_hash: "1841abc9"
translator: agent
reviewed_by: ""
---

- Một trạng thái của $m$ qubit là một vectơ có độ dài $1$ với một biên độ thực cho mỗi từ có độ dài $m$. Một phép đo cho một từ với bình phương biên độ của nó làm xác suất. Các đường đi đến cùng một từ cộng các dấu của chúng lại, và chúng có thể triệt tiêu nhau.
- Một ánh xạ trực giao sao chép được hai trạng thái chỉ khi chúng trực giao hoặc bằng nhau sai khác dấu (@prop:bqpc-no-cloning).
- Một mạch Boole có $s$ cổng và $l$ đầu ra trở thành một mạch gồm không quá $8s + l$ cổng Toffoli, cộng các đầu ra vào $l$ qubit và xóa các qubit làm việc của nó (@lem:bqpc-reversible).
- $\mathrm{BPP} \subseteq \mathrm{BQP}$ (@thm:bqpc-bpp). Sai số có thể làm cho không quá $2^{-q(n)}$ với mỗi đa thức $q$ (@prop:bqpc-amplify).
- Các sai số của các cổng trực giao cộng dồn theo chuẩn. Nếu hai trạng thái sai khác nhau không quá $\varepsilon$, thì các xác suất của một tập kết quả sai khác nhau không quá $2 \varepsilon$ (@lem:bqpc-errors).
- Với $h$ cổng Hadamard, xác suất của kết quả $1$ là $2^{-h} (E - O)$, trong đó $E$ và $O$ đếm các cặp đường đi (@lem:bqpc-paths). Do đó $\mathrm{BQP} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$ (@thm:bqpc-pp).
- Thuật toán Simon tìm ra từ ẩn của một hàm trên $\{0, 1\}^n$ bằng $n + 2$ câu hỏi và với xác suất lớn hơn $\frac34$. Một thuật toán ngẫu nhiên xác định với xác suất ít nhất là $\frac23$ xem từ ẩn có phải là $0^n$ hay không cần $q$ câu hỏi với $q (q-1) \geq \frac23 (2^n - 1)$ (@thm:bqpc-simon). Có một lời sấm $A$ với $\mathrm{BQP}^A \not\subseteq \mathrm{BPP}^A$ (@cor:bqpc-simon-oracle).
- Một mạch xác định với sai số không quá $\frac13$ xem một trong $N$ vị trí có được đánh dấu hay không cần ít nhất $\frac{1}{12} \sqrt N$ câu hỏi (@thm:bqpc-bbbv). Có một lời sấm $A$ với $\mathrm{NP}^A \not\subseteq \mathrm{BQP}^A$ (@cor:bqpc-np-oracle).
- Một mạch có một câu hỏi đến $f$ và một câu hỏi đến $g$ cho kết quả $0$ với xác suất $\frac12 (1 + \Phi(f, g))$ (@prop:bqpc-forrelation).
- Chỉ phát biểu, không chứng minh: các cổng Hadamard và Toffoli xấp xỉ được mỗi cổng trực giao, với thêm các qubit (@thm:bqpc-shi), $\mathrm{FACTOR} \in \mathrm{BQP}$ (@thm:bqpc-shor), và có một lời sấm $A$ với $\mathrm{BQP}^A \not\subseteq \mathrm{PH}^A$ (@thm:bqpc-raz-tal).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lvert \psi \rangle$ | một trạng thái của một số qubit | @sec:bqpc-qubits |
| $\lvert x \rangle$ | trạng thái cơ sở của từ $x$ | @sec:bqpc-qubits |
| $H$ | cổng Hadamard | @sec:bqpc-circuits |
| $X$ | cổng Pauli lật một chữ cái | @sec:bqpc-circuits |
| $Z$ | cổng Pauli đổi dấu ứng với chữ cái $1$ | @sec:bqpc-circuits |
| $x \oplus y$ | tổng của hai từ môđun $2$ tại mỗi vị trí | @sec:bqpc-circuits |
| $\mathrm{BQP}$ | các tập mà mạch lượng tử quyết định trong thời gian đa thức với sai số nhỏ | @sec:bqpc-class |
| $E$ | số các cặp đường đi có cùng điểm cuối và dấu bằng nhau | @sec:bqpc-simulation |
| $O$ | số các cặp đường đi có cùng điểm cuối và dấu khác nhau | @sec:bqpc-simulation |
| $x \cdot y$ | với các từ, $x_1 y_1 + \dots + x_n y_n$ môđun $2$ | @sec:bqpc-simon |
| $V_s$ | không gian các từ $y$ có $s \cdot y = 0$ | @sec:bqpc-simon |
| $\mathrm{BQP}^A$ | lớp $\mathrm{BQP}$ cho các mạch có câu hỏi đến $A$ | @sec:bqpc-simon |
| $\Phi(f, g)$ | tương quan Fourier của $f$ và $g$ | @sec:bqpc-beyond |
