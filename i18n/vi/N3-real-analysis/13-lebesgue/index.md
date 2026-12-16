---
title: Độ đo không, tiêu chuẩn Lebesgue và một tích phân Lebesgue đầu tiên
source: content/N3-real-analysis/13-lebesgue/index.md
source_hash: "ff703f25"
translator: agent
reviewed_by: ""
---

Những hàm bị chặn nào có tích phân Riemann? N1 đã trả lời trong các trường hợp đặc biệt: hàm liên tục, hàm đơn điệu, hàm Thomae. Hàm Dirichlet, bằng $1$ trên các số hữu tỉ và $0$ trên các số vô tỉ, không có tích phân. Sự khác biệt nằm ở kích thước của tập các điểm mà hàm số gián đoạn. Các số hữu tỉ của $[0, 1]$ tạo thành một tập vô hạn và trù mật, nhưng chúng nằm gọn trong các khoảng mở có tổng độ dài nhỏ hơn mọi $\varepsilon > 0$ (@fig:leb-opening). Các tập có tính chất này có độ đo không.

::: figure fig:leb-opening {fig=n3-leb-opening width=0.85}
Các số hữu tỉ đầu tiên của $[0, 1]$, được liệt kê thành $q_1 = 0$, $q_2 = 1$, $q_3 = \frac12$, $q_4 = \frac13$, $q_5 = \frac23$, $q_6 = \frac14$ và cứ thế, mỗi số có một khoảng mở độ dài $\varepsilon / 2^{k}$ quanh $q_k$, với $\varepsilon = \frac12$. Các khoảng phủ mọi số hữu tỉ của $[0, 1]$, và tổng độ dài của chúng bằng $\varepsilon$.
:::

Năm 1902, Henri Lebesgue chứng minh rằng một hàm bị chặn trên $[a, b]$ khả tích Riemann đúng khi tập các điểm gián đoạn của nó có độ đo không. N1 đã phát biểu tiêu chuẩn này mà không chứng minh (@rem:ri-lebesgue). Chương này chứng minh nó bằng dao độ của một hàm số và tính compact của $[a, b]$. Tiêu chuẩn này giải quyết mọi ví dụ của N1 cùng một lúc. Nó cũng cho thấy các giới hạn của tích phân Riemann. Có một tập đóng không chứa khoảng nào mà hàm chỉ tiêu của nó không có tích phân. Có những dãy Cauchy các hàm bậc thang đối với khoảng cách $\int |\varphi - \psi|$ không có giới hạn khả tích Riemann.

Nửa sau của chương xây dựng một tích phân rộng hơn. Ta theo phương pháp của Frigyes Riesz: các dãy tăng của hàm bậc thang định nghĩa các hàm trên, và hiệu của các hàm trên là các hàm khả tích Lebesgue. Khái niệm kích thước duy nhất mà ta cần là độ đo không. Mọi hàm khả tích Riemann đều khả tích Lebesgue, với cùng tích phân. Chương kết thúc với các định lý hội tụ, chỉ được phát biểu, và kế hoạch của tập sách về độ đo và tích phân.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một tập số thực có độ đo không hay không, và chứng minh rằng một khoảng thì không;
- tính dao độ của một hàm số tại một điểm, và dùng nó để mô tả các điểm liên tục;
- chứng minh tiêu chuẩn Lebesgue cho tính khả tích Riemann, và dùng nó để xác định những hàm nào khả tích;
- mô tả một tập Cantor béo, và giải thích vì sao hàm chỉ tiêu của nó không khả tích Riemann;
- phát biểu các tính chất đúng hầu khắp nơi, và giải thích vì sao các hàm bậc thang không đầy đủ đối với khoảng cách $\int |\varphi - \psi|$;
- định nghĩa tích phân Lebesgue từ các hàm bậc thang theo phương pháp của Riesz, và chứng minh rằng nó mở rộng tích phân Riemann.

## Kiến thức cần có

Từ N1, bạn cần phân hoạch, tổng trên và tổng dưới và tích phân Riemann (@def:ri-partition, @def:lower-sum, @def:upper-sum, @def:refinement, @lem:ri-refinement, @def:riemann-integrable), tiêu chuẩn Riemann (@thm:riemann-criterion) và độ chênh trên một mảnh (@lem:ri-oscillation). Bạn cũng cần tổng Riemann với đường kính nhỏ (@thm:riemann-sums-converge), hàm Thomae (@prop:cont-thomae) và các điểm gián đoạn của hàm đơn điệu (@prop:monotone-discontinuities-countable). Từ các chương trước, bạn cần định lý Heine-Borel (@thm:cpt-heine-borel), bổ đề số Lebesgue (@thm:cpt-lebesgue-number) và tập Cantor (@def:cpt-cantor-set, @thm:cpt-cantor-set). Bạn cũng cần các tập $F_\sigma$ (@def:baire-f-sigma, @thm:baire-continuity-points) và khoảng cách $L^1$ không đầy đủ trên $C[0, 1]$ (@prop:cmpl-l1-incomplete).
