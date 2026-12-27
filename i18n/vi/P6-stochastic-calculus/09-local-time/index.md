---
title: "Thời gian địa phương và công thức Tanaka"
source: content/P6-stochastic-calculus/09-local-time/index.md
source_hash: "002d59ab"
translator: agent
reviewed_by: ""
---

Một quỹ đạo Brown ở tại mức $0$ trong bao lâu? Tập $\{s \le 1 : B_s = 0\}$ có độ đo Lebesgue $0$, nên nếu đo bằng thời gian thông thường thì câu trả lời là $0$. Ở thang đo đúng thì không phải vậy: thời gian ở trong dải $(-\varepsilon, \varepsilon)$ cho đến $t$, chia cho $2\varepsilon$, có giới hạn $L^0_t$ khi $\varepsilon \to 0$, đó là thời gian địa phương tại $0$. Điều này cũng đúng tại mọi mức $a$, và các thời gian địa phương lập thành một trường $(a, t) \mapsto L^a_t$ liên tục theo cả hai biến. @fig:ltim-surface vẽ trường này cho một quỹ đạo.

::: figure fig:ltim-surface {fig=p6-ltim-surface width=0.75}
Các thời gian địa phương của một quỹ đạo Brown trên $[0, 1]$, quỹ đạo của @ex:ltim-one-path, vẽ thành các biên dạng $a \mapsto L^a_t$ tại $t = 0.25$ (nét liền), $0.5$ (nét đứt), $0.75$ (nét chấm) và $1$ (nét gạch chấm). Mỗi biên dạng liên tục theo $a$, và biên dạng tại thời điểm sau nằm phía trên biên dạng tại thời điểm trước. Hai biên dạng trùng nhau tại các mức mà quỹ đạo không chạm tới trong khoảng giữa hai thời điểm đó. Diện tích dưới biên dạng tại $t = 1$ là $0.9970$, gần bằng $1$.
:::

Hàm $\lvert x \rvert$ có một điểm gãy tại $0$, và công thức Itô không áp dụng được cho nó. Công thức Tanaka (Mục 9.2) khắc phục điều này: $\lvert X_t - a \rvert$ bằng $\lvert X_0 - a \rvert + \int_0^t \operatorname{sgn}(X_s - a) \, dX_s$ cộng với một quá trình tăng $L^a$, quá trình này chỉ tăng khi $X = a$. Đó là thời gian địa phương của một semimartingale liên tục $X$ tại $a$. Mục 9.3 mở rộng công thức cho các hàm là hiệu của hai hàm lồi, và Mục 9.4 chứng tỏ rằng $a \mapsto L^a_t$ là một mật độ của thời gian mà $X$ ở gần mỗi mức. Với chuyển động Brown, các thời gian địa phương có một phiên bản liên tục theo $(a, t)$ (Mục 9.5).

Tiếp theo là ba ứng dụng. Định lý Lévy (Mục 9.6) nói rằng $(\lvert B \rvert, L^0)$ có cùng phân phối với $(S - B, S)$, trong đó $S$ là cực đại tích lũy của $B$; chứng minh dùng bổ đề phản xạ Skorokhod. Công thức Tanaka viết chuyển động Brown của phương trình Tanaka $dX = \operatorname{sgn}(X) \, dB$ thành một hàm của $\lvert X \rvert$, nên không nghiệm nào thích nghi với bộ lọc đầy đủ hóa của $B$ (Mục 9.7). Các định lý của Ray và Knight (Mục 9.8) mô tả các thời gian địa phương tại thời điểm $T_1$ khi $B$ đạt tới $1$ lần đầu: xét theo mức, chúng là một quá trình Bessel bình phương.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa thời gian địa phương của một semimartingale liên tục bằng công thức Tanaka, và tính trung bình của nó cho chuyển động Brown;
- áp dụng công thức Itô-Tanaka cho các hàm là hiệu của hai hàm lồi;
- dùng công thức thời gian lưu trú để đổi các tích phân theo thời gian thành các tích phân theo mức;
- chứng minh rằng các thời gian địa phương của chuyển động Brown liên tục theo mức, và ước lượng chúng bằng thời gian ở trong một dải;
- giải bài toán phản xạ Skorokhod, và chứng minh định lý Lévy về $(\lvert B \rvert, L^0)$;
- giải thích vì sao phương trình Tanaka không có nghiệm nào thích nghi với bộ lọc đầy đủ hóa của chuyển động Brown của nó;
- phát biểu định lý thứ nhất của Ray và Knight, và kiểm tra các trung bình trong đó bằng một bước ngẫu nhiên.

## Kiến thức cần có

Từ Chương 1: các semimartingale liên tục và móc của chúng (@def:qvs-semimartingale, @thm:qvs-semimartingale-bracket, @cor:qvs-bracket-zero). Từ Chương 2: tích phân và các quy tắc của nó (@thm:itoi-integral, @cor:itoi-isometry, @prop:itoi-stopping, @eq:itoi-associativity, @def:itoi-semimartingale-integral, @thm:itoi-dominated). Từ Chương 3: công thức Itô (@thm:itof-ito) và các quá trình Bessel bình phương (@def:itof-bessel, @eq:itof-squared-bessel). Từ Chương 4: đặc trưng Lévy và tích phân của hàm dấu (@thm:bdg-levy, @ex:bdg-sgn-bm), và các bất đẳng thức Burkholder-Davis-Gundy (@thm:bdg-bdg). Từ Chương 6: phương trình Tanaka (@prop:wsol-tanaka). Từ N6: định lý π-λ (@thm:salg-pi-lambda), hội tụ đơn điệu và hội tụ bị trội (@thm:mct-monotone, @thm:mct-dominated) và định lý Fubini (@thm:fub-fubini). Từ P4: định lý Kolmogorov-Chentsov (@thm:bmc-kolmogorov-chentsov), các điều kiện thông thường (@def:ctm-usual-conditions), nguyên lý phản xạ (@thm:ctm-reflection, @cor:ctm-maximum) và các thời điểm chạm mức (@prop:ctm-first-passage).

Bộ lọc $(\mathcal{F}_t)$ thỏa mãn các điều kiện thông thường, và $B$ là một chuyển động Brown đối với $(\mathcal{F}_t)$ xuất phát từ $0$, trừ khi một điểm xuất phát khác được nêu ra. Một semimartingale liên tục được viết là $X = X_0 + M + A$, có móc $\langle X \rangle = \langle M \rangle$, và $\lvert A \rvert_t$ là biến phân toàn phần của $A$ trên $[0, t]$. Như trong Chương 4, $\operatorname{sgn}(x) = 1$ khi $x > 0$ và $\operatorname{sgn}(x) = -1$ khi $x \le 0$. Ta viết $\varphi$ và $\Phi$ cho mật độ và hàm phân phối của phân phối chuẩn tắc, và $p_t(a) = (2 \pi t)^{-1/2} e^{-a^2/(2t)}$ cho mật độ của $B_t$.
