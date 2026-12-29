---
title: "Không có hệ thống bỏ phiếu nào thiếu người dẫn đầu"
source: content/D9-boolean-functions/07-influences-and-juntas/01-kkln-opening.md
source_hash: "356ea55a"
translator: agent
reviewed_by: ""
---

Một quy tắc bỏ phiếu cho hai ứng viên là một hàm Boole $f \colon \{-1, 1\}^n \to \{-1, 1\}$. Độ ảnh hưởng $\operatorname{Inf}_i[f]$ của @def:infl-influence là xác suất để người bỏ phiếu $i$ quyết định kết quả khi các phiếu khác có phân phối đều và độc lập. Một quy tắc công bằng có $\mathbb{E}[f] = 0$, nên $\operatorname{Var}(f) = 1$. Theo bất đẳng thức Poincaré (@thm:infl-poincare), mỗi quy tắc công bằng cho một người bỏ phiếu nào đó độ ảnh hưởng ít nhất là $1/n$. Một quy tắc có thể giữ tất cả các độ ảnh hưởng ở cỡ này không, hay phải có một người bỏ phiếu có độ ảnh hưởng lớn hơn nhiều?

Lấy $n = 7090$. Bất đẳng thức Poincaré cho phép một quy tắc công bằng $f$ với $\operatorname{MaxInf}[f] = 1/7090 \approx 0.000141$. Quy tắc tốt nhất của Chương 2 là hàm bộ lạc của @def:infl-tribes với $w = 10$ và $s = s_{10} = 709$ bộ lạc, nên ta lại có $n = 7090$. Theo @prop:infl-tribes, mỗi bit của nó có độ ảnh hưởng

$$ \operatorname{Inf}_i[\mathrm{Tribes}_{10, 709}] = 2^{-9} \, (1 - 2^{-10})^{708} \approx 0.000978 , $$

khoảng $6.9$ lần cận Poincaré. Quy tắc này gần công bằng: giá trị $-1$ (“đúng”) có xác suất $1 - (1 - 2^{-10})^{709} \approx 0.499787$, và $\operatorname{Var}(f) > 0.9999998$. Để so sánh, $\ln n / n \approx 0.00125$, và độ ảnh hưởng của hàm bộ lạc xấp xỉ $0.78$ lần số này. Vậy giữa cận và ví dụ tốt nhất có một thừa số khoảng $\ln n$. Một hàm khéo hơn có thể hạ xuống tới $1/n$ không, hay một thừa số cỡ $\ln n$ là cần thiết?

@sec:kkln-kkl trả lời câu hỏi này. Mỗi hàm Boole $f$ trên $n$ bit có một tọa độ với độ ảnh hưởng ít nhất là $\operatorname{Var}(f) \ln n / (n \ln 81)$. Với $n = 7090$ và một quy tắc công bằng, số này xấp xỉ $0.000285$, gấp đôi cận Poincaré. Khi $n$ tăng, thừa số $\ln n / \ln 81$ tăng không bị chặn. Các hàm bộ lạc cho thấy không có cận nào có cỡ lớn hơn là đúng: theo phần 4 của @prop:infl-tribes, độ ảnh hưởng của chúng tương đương tiệm cận với $\ln n / n$. @fig:kkln-influences vẽ cả hai họ hàm.

Cận này có một ý nghĩa đối với các cuộc bầu cử. Nếu quy tắc là hàm tăng, thì theo @prop:infl-monotone, một người bỏ phiếu bị mua chuộc để bỏ phiếu $-1$ làm $\mathbb{E}[f]$ giảm một lượng bằng độ ảnh hưởng của người đó. Với định lý này, một liên minh cỡ $n / \ln n$ người bỏ phiếu có thể đưa xác suất của “đúng” tới gần $1$, và @exr:kkln-coalition phát biểu chính xác điều này. Theo phần ghi chú của [@odonnell2014, Chapter 9], Ben-Or và Linial đã hỏi tác động của những liên minh như vậy có thể nhỏ đến mức nào, và họ đưa ra giả thuyết rằng độ ảnh hưởng lớn nhất có cỡ $\ln n / n$.

## Bao nhiêu bit có thể có vai trò

Câu hỏi thứ hai xét tổng độ ảnh hưởng. Cho $\mathbf{I}[f] = 3$ và $n = 10^6$. Trong một triệu bit, có thể có bao nhiêu bit có vai trò? Hàm chẵn lẻ $x_1 x_2 x_3$ có $\mathbf{I}[f] = 3$ và phụ thuộc vào $3$ bit. Hàm đa số của $13$ bit có $\mathbf{I}[f] = 13 \binom{12}{6} 2^{-12} = 12012 / 4096 \approx 2.93$ và phụ thuộc vào $13$ bit. Nhưng một hàm có thể phụ thuộc một chút vào mọi bit. Cho $f(x) = x_1 x_2 x_3$, trừ tại các điểm có $x_4 = \dots = x_n = -1$, ở đó $f(x) = -x_1 x_2 x_3$. Khi đó các bit $1, 2, 3$ có độ ảnh hưởng $1$, và mỗi bit $i \ge 4$ có độ ảnh hưởng $2^{4 - n}$, vì nó chỉ làm thay đổi $f$ khi $n - 4$ bit khác từ $4$ đến $n$ đều bằng $-1$. Vậy $\mathbf{I}[f] = 3 + (n - 3) \, 2^{4 - n}$, lớn hơn $3$ một chút, và $f$ phụ thuộc vào tất cả các bit của nó.

Vì vậy câu hỏi đúng là tìm một hàm của ít bit gần với $f$. Định lý Friedgut trong @sec:kkln-friedgut nói rằng: với mỗi $\varepsilon \in (0, 1]$, hàm $f$ là $\varepsilon$-gần một hàm của nhiều nhất $27^{\mathbf{I}[f]/\varepsilon}$ bit, và số này không phụ thuộc vào $n$. Với ví dụ ở trên, $f$ là $2^{-(n-3)}$-gần hàm chẵn lẻ của $3$ bit. Cận $27^{\mathbf{I}[f]/\varepsilon}$ rất lớn: với $\mathbf{I}[f] = 3$ và $\varepsilon = 0.1$, nó bằng $27^{30} \approx 8.7 \cdot 10^{42}$, nên với $n = 10^6$ nó không cho ta biết gì. Nó chỉ có nội dung khi $n$ còn lớn hơn nữa, và @sec:kkln-sharp chỉ ra rằng số bit này phải tăng theo hàm mũ của $\mathbf{I}[f]$.

Cả hai định lý đều dựa trên cùng một điều. Với một hàm Boole $f$, đạo hàm $D_i f$ nhận các giá trị $-1$, $0$ và $1$, và nó bằng $0$ bên ngoài một tập có xác suất $\operatorname{Inf}_i[f]$. Bất đẳng thức siêu co của Chương 6 nói rằng một hàm như vậy, nếu tập đó nhỏ, có phần lớn trọng lượng Fourier ở các bậc cao. Các bậc cao làm $\mathbf{I}[f]$ lớn. Vậy các độ ảnh hưởng nhỏ và tổng độ ảnh hưởng nhỏ không thể cùng xảy ra, và chương này phát biểu chính xác điều đó dưới nhiều dạng.

::: check chk:kkln-opening

1. Với $n = 7090$, hãy chia độ ảnh hưởng của hàm bộ lạc cho $1/n$ và cho $\ln n / n$.
2. Trong hàm $f$ có $\mathbf{I}[f]$ lớn hơn $3$ một chút, tại sao bit $5$ có độ ảnh hưởng $2^{4 - n}$ chứ không phải $2^{3 - n}$?
3. Với một quy tắc công bằng trên $n = 100$ bit, bất đẳng thức Poincaré và cận $\operatorname{Var}(f) \ln n / (n \ln 81)$ cho ta biết gì? Cận nào lớn hơn?
:::
