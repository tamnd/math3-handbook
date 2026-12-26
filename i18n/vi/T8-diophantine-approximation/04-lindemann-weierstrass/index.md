---
title: "Định lý Lindemann-Weierstrass"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/index.md
source_hash: "89c38546"
translator: agent
reviewed_by: ""
---

Hữu hạn hàm mũ với số mũ đại số và hệ số đại số có thể có tổng bằng không hay không? Công thức Euler cho $e^{i\pi} + 1 = 0$, nhưng số mũ $i\pi$ không phải là số đại số. Trong @fig:dlwt-conjugates, các số mũ là số đại số. Chứng minh của chương này làm việc với mọi liên hợp của chúng cùng một lúc.

::: figure fig:dlwt-conjugates {fig=t8-dlwt-conjugates width=0.75}
Các số mũ $0$, $\sqrt[3]{2}$ và $1 + i$ của một tổng $\beta_1 + \beta_2e^{\sqrt[3]{2}} + \beta_3e^{1+i}$ là các điểm đặc. Các điểm rỗng là các liên hợp khác của chúng trên $\mathbb{Q}$, với $\omega = e^{2\pi i/3}$.
:::

Chương 3 đã chứng minh rằng $e$ và $\pi$ siêu việt. Chương này chứng minh một định lý chứa cả hai kết quả đó. Chỉ trong một bước, định lý này cũng giải quyết câu hỏi về tính siêu việt của các giá trị của $\exp$, $\sin$, $\cos$, $\tan$ và $\log$ tại các điểm đại số.

## Mục tiêu

Sau chương này, bạn có thể:

- chuyển qua lại giữa hai cách phát biểu của định lý Lindemann-Weierstrass;
- biến một hệ thức giữa các hàm mũ thành một hệ thức có hệ số nguyên, chứa các tập liên hợp đầy đủ;
- chứng minh định lý bằng tích phân Hermite, và theo dõi chứng minh trong một ví dụ nhỏ;
- xác định rằng nhiều số lập từ $\exp$, $\sin$ và $\log$ là số siêu việt;
- nói hàm $E$ là gì và định lý của Siegel và Shidlovskii cho thêm điều gì;
- rút ra các hệ quả của giả thuyết Schanuel, và nói hệ quả nào trong số đó đã được biết.

## Kiến thức cần có

Từ Chương 3, bạn cần đồng nhất thức Hermite (@lem:dliu-hermite-identity) và bốn bước của @sec:dliu-hermite. Từ A5, bạn cần nhóm Galois (@def:ftgt-galois-group), đa thức tối tiểu dưới dạng một tích trên một quỹ đạo (@prop:ftgt-orbit-minpoly), và [[algebraically-independent|sự độc lập đại số]] (@def:aclo-independent). Từ T2, bạn cần các số nguyên đại số của một [[number-field|trường số]] (@def:nfld-ring-of-integers). Tích phân dọc theo đoạn thẳng lấy từ N5. Các [[algebraic-number|số đại số]] tạo thành trường $\overline{\mathbb{Q}} \subset \mathbb{C}$, và trường này đóng đại số (@prop:aclo-qbar-closed).
