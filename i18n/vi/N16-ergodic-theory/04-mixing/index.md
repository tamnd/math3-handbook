---
title: "Tính ergodic, trộn yếu và trộn"
source: content/N16-ergodic-theory/04-mixing/index.md
source_hash: "e2c59f03"
translator: agent
reviewed_by: ""
---

Hãy rót sữa vào một tách cà phê rồi khuấy. Chẳng bao lâu, mỗi thìa đều có cùng tỉ lệ sữa. Nếu bạn chỉ xoay chiếc tách, sữa đi vòng quanh và mãi mãi vẫn là một vệt trắng. @fig:wmx-opening cho thấy hai ánh xạ của xuyến làm hai việc này. Cả hai đều bảo toàn diện tích, và cả hai đều ergodic. Vậy khác biệt nằm ở đâu?

::: figure fig:wmx-opening {fig=n16-wmx-opening width=0.95}
Một đĩa tròn sau $0$, $2$, $4$ và $8$ bước. Trên: ánh xạ con mèo, với $4000$ điểm của đĩa trong hình vuông cuối. Dưới: một phép tịnh tiến của xuyến.
:::

Chương này so sánh tập $T^{-n}B$ gồm các điểm nằm trong $B$ tại thời điểm $n$ với một tập $A$ các điểm xuất phát. Tính ergodic nói rằng hai tập độc lập khi lấy trung bình theo $n$. Tính trộn nói rằng chúng trở nên độc lập khi $n$ tăng. Nằm giữa hai tính chất này là tính trộn yếu, trong đó sự độc lập đúng tại hầu hết các thời điểm. Tính chất này truyền được sang các tích và sang nhiều thời điểm cùng một lúc, và chứng minh định lý Szemerédi trong Chương 11 cần đến nó.

## Mục tiêu

Sau chương này bạn có thể:

- dựa vào một ma trận để quyết định một phép dịch Markov hay một ánh xạ của xuyến có ergodic hoặc trộn hay không;
- dùng năm dạng của tính trộn yếu, và tìm các hàm riêng ngăn cản tính chất này;
- tìm giới hạn của các trung bình dọc theo nhiều lũy thừa của một ánh xạ;
- xây dựng phép biến đổi Chacon bằng cách cắt và xếp chồng, và chứng minh rằng nó trộn yếu mà không trộn;
- tính các tương quan một cách chính xác và bằng các mẫu.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ và các ví dụ của chúng (@def:mps-system, @thm:mps-toral, @def:mps-markov), toán tử $U_T$ (@def:mps-koopman) và các dạng của tính ergodic (@thm:mps-ergodic-forms). Từ Chương 2 bạn cần các tháp Rokhlin (@thm:prc-rokhlin), và từ Chương 3 định lý ergodic trung bình (@thm:bkh-von-neumann). N6 cho định lý duy nhất đối với các độ đo hữu hạn (@thm:salg-uniqueness) và định lý Fubini (@thm:fub-fubini). N7 cho các toán tử compact và định lý phổ cho chúng (@prop:fred-ideal, @thm:cst-spectral). A1 và A2 có định lý Perron và các ma trận bất khả quy và nguyên thủy (@thm:perron-positive, @def:man-irreducible, @def:man-primitive). P1 có phân phối dừng của một xích Markov (@thm:stationary-exists-unique), và P3 có phép xấp xỉ bằng một phần hữu hạn (@lem:indep-approximation).

Trong chương này $(X, \mathcal{B}, \mu, T)$ là một hệ, nên $\mu(X) = 1$. Không định lý nào ở đây cần một ánh xạ khả nghịch hay một không gian chuẩn, trừ khi ta nói rõ. Ta viết $U$ thay cho $U_T$ khi chỉ có một ánh xạ. Mọi hàm trong $L^2 = L^2(\mu)$ là hàm phức, và $\langle f, g \rangle = \int f \overline{g} \, d\mu$.
