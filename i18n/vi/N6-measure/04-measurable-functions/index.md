---
title: "Hàm đo được"
source: content/N6-measure/04-measurable-functions/index.md
source_hash: "f77974e9"
translator: agent
reviewed_by: ""
---

Ý tưởng của Lebesgue trong Chương 1 là chia miền giá trị của một hàm, chứ không chia miền xác định của nó. Hãy chia các độ cao của $f \ge 0$ thành các lớp dày $2^{-n}$, và làm tròn xuống mỗi giá trị của $f$ về đáy của lớp chứa nó. Kết quả là một hàm bậc thang $\varphi_n$ nằm dưới đồ thị của $f$, như trong @fig:mfn-opening, và nó nhận mỗi giá trị trên một tập có dạng $\{a \le f < b\}$. Để gán cho hàm bậc thang một diện tích, ta phải đo được các tập này. Một hàm có các tập $\{f > t\}$ đo được là một hàm đo được, và chương này nói về những hàm như vậy.

::: figure fig:mfn-opening {fig=n6-mfn-opening width=0.95}
Hàm $f(x) = 1 + \sin(3x)/2 + x/4$ trên $[0, 3]$ và, từ trái sang phải, các hàm bậc thang $\varphi_1$, $\varphi_2$ và $\varphi_3$ nằm dưới đồ thị của nó. Hàm bậc thang $\varphi_n$ làm tròn xuống mỗi giá trị của $f$ về một bội của $2^{-n}$. Mỗi bậc của $\varphi_n$ nằm trên một tập $\{k 2^{-n} \le f < (k + 1) 2^{-n}\}$, tập này có thể là hợp của vài khoảng.
:::

Một ánh xạ đo được kéo các tập đo được về các tập đo được, và với các hàm thực chỉ cần kiểm tra các tập $\{f > t\}$ (@sec:mfn-measurable). Tổng, tích và giới hạn từng điểm của các hàm đo được là đo được, nên ta không bao giờ ra khỏi lớp này khi lấy giới hạn (@sec:mfn-operations). Mỗi hàm đo được $f \ge 0$ là giới hạn của một dãy tăng các hàm đơn giản, chính là các hàm bậc thang của hình vẽ (@sec:mfn-simple). Các thay đổi trên một tập không không quan trọng, và độ đo đầy đủ làm cho điều này trở nên dễ dàng (@sec:mfn-ae). Sau đó hai định lý nói rằng các hàm đo được gần tốt như các hàm tốt nhất. Hội tụ từng điểm gần như là hội tụ đều (@sec:mfn-egorov), và một hàm đo được gần như liên tục (@sec:mfn-lusin). Cuối cùng, một ánh xạ đo được mang một độ đo thành một độ đo mới, độ đo ảnh (@sec:mfn-image). Trong xác suất đây là luật phân phối của một biến ngẫu nhiên (@sec:mfn-link-p1).

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra một hàm có đo được hay không bằng các tập $\{f > t\}$, và chứng minh rằng các hàm liên tục và các hàm đơn điệu là đo được Borel;
- chứng minh rằng tổng, tích, cận trên đúng và giới hạn từng điểm của các hàm đo được là đo được;
- viết một hàm đơn giản ở dạng chuẩn, và dựng các hàm bậc thang tăng của một hàm đo được $f \ge 0$;
- giải thích vì sao một thay đổi trên một tập không giữ cho một hàm đo được khi độ đo là đầy đủ;
- phát biểu và chứng minh các định lý Egorov và Lusin, và đưa ra các ví dụ mà giả thiết của chúng không thỏa;
- tính ảnh của một độ đo qua một ánh xạ, và hàm phân phối $t \mapsto \mu\{|f| > t\}$.

## Kiến thức cần có

Từ Chương 2 bạn cần σ-đại số (@def:salg-sigma-algebra), σ-đại số sinh bởi một họ (@def:salg-generated), các tập Borel và các họ sinh của chúng (@def:salg-borel, @prop:salg-borel-generators), độ đo và tính liên tục của nó (@def:salg-measure, @thm:salg-continuity), tập không và độ đo đầy đủ (@def:salg-null-set, @def:salg-complete). Từ Chương 3 bạn cần độ đo Lebesgue (@def:omeas-lebesgue-measure) và tính chính quy của nó (@thm:omeas-regularity, @cor:omeas-borel-modulo-null). Từ N1 bạn cần hội tụ đều (@def:uniform-convergence) và lim sup của một dãy (@def:limsup). Từ G1 bạn cần định lý mở rộng Tietze (@thm:ury-tietze-unbounded).
