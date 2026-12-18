---
title: "Độ đo ngoài và cách dựng độ đo Lebesgue"
source: content/N6-measure/03-lebesgue-measure/index.md
source_hash: "40f2be7d"
translator: agent
reviewed_by: ""
---

Một tập số thực không phải là khoảng thì dài bao nhiêu? @fig:omeas-opening cho thấy một cách để tìm câu trả lời. Tập $E$ gồm một khoảng và một dãy điểm dồn về $0.9$. Ta phủ $E$ bằng các khoảng mở và cộng độ dài của chúng. Một khoảng cho tổng $0.80$, hai khoảng cho $0.70$, và một phủ đặt một khoảng ngắn quanh mỗi điểm cho $0.41$. Mỗi phủ tốt hơn cho một tổng nhỏ hơn, và không phủ nào làm tốt hơn $0.3$, độ dài của phần khoảng. Tổng tốt nhất trên mọi phủ là độ đo ngoài của $E$, và chương này biến nó thành độ đo Lebesgue.

::: figure fig:omeas-opening {fig=n6-omeas-opening width=0.9}
Tập $E = [0.2, 0.5] \cup \{0.9 - 0.3 \cdot 2^{-n} : n \ge 0\} \cup \{0.9\}$ trên đường dưới cùng, và ba phủ của $E$ bằng các khoảng mở. Từ trên xuống, các tổng là $0.8$, $0.7$ và $0.40875$. Phủ cuối đặt một khoảng dài $0.04 \cdot 2^{-n}$ quanh mỗi điểm $0.9 - 0.3 \cdot 2^{-n}$ với $n \le 5$ và một khoảng dài $0.01$ quanh các điểm còn lại. Các khoảng ngắn hơn quanh các điểm đẩy tổng xuống gần $0.3$.
:::

Chương 1 đã chỉ ra rằng không thể định nghĩa độ dài cho mọi tập con của $\mathbb{R}$, và Chương 2 đã cho khung gồm một $\sigma$-đại số và một độ đo. Chương này lấp đầy cái khung ấy. Độ đo ngoài gán cho mọi tập một kích thước nhưng không cộng tính (@sec:omeas-outer). Phép thử của Carathéodory chọn ra các tập mà trên đó nó cộng tính (@sec:omeas-caratheodory), và với các khoảng, điều này cho độ đo Lebesgue trên một $\sigma$-đại số chứa các tập Borel (@sec:omeas-lebesgue, @sec:omeas-regularity). Cùng cách dựng ấy mở rộng mọi tiền độ đo (@sec:omeas-extension), cho một độ đo ứng với mỗi hàm tăng liên tục phải (@sec:omeas-stieltjes) và dùng được trong $\mathbb{R}^n$ (@sec:omeas-rn). Mục cuối chứng minh sự tồn tại của luật đều mà P1 đã thừa nhận (@sec:omeas-link-p1).

## Mục tiêu

Sau chương này bạn có thể:

- tính độ đo ngoài từ các phủ, và chứng minh rằng độ đo ngoài của một khoảng bằng độ dài của nó;
- chứng minh rằng các tập qua được phép thử của Carathéodory lập thành một $\sigma$-đại số, và nó chứa các tập Borel;
- kẹp một tập đo được giữa một tập compact và một tập mở;
- mở rộng một tiền độ đo thành một độ đo, và dựng độ đo Lebesgue-Stieltjes của một hàm tăng liên tục phải;
- đếm các hình vuông nhị phân để chặn độ đo của một tập phẳng, và so sánh độ đo Lebesgue với thể tích Jordan;
- chứng minh rằng độ đo Lebesgue là độ đo bất biến tịnh tiến duy nhất trên $\mathbb{R}^n$ với $m([0, 1]^n) = 1$.

## Kiến thức cần có

Từ Chương 2 bạn cần $\sigma$-đại số (@def:salg-sigma-algebra), các tập Borel (@def:salg-borel), độ đo (@def:salg-measure) và tính liên tục của nó dọc các dãy đơn điệu (@thm:salg-continuity), và tập không (@def:salg-null-set). Từ N3 bạn cần các tập có độ đo không (@def:leb-measure-zero) và định lý nói rằng một khoảng không phải là tập không (@thm:leb-interval-not-null). Bạn cũng cần tập Cantor béo (@prop:leb-fat-cantor), tập Cantor (@def:cpt-cantor-set, @thm:cpt-cantor-set) và hàm Cantor (@prop:bv-cantor-function). Từ N2 bạn cần định lý Heine-Borel (@thm:heine-borel) và thể tích Jordan (@def:content-zero, @def:jordan-measurable). Mục cuối dùng hàm phân phối và hàm phân vị của P1 (@def:distribution-function, @def:quantile-function).
