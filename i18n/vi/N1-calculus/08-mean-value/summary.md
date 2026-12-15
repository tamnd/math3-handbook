---
title: Tóm tắt
source: content/N1-calculus/08-mean-value/summary.md
source_hash: "efa56993"
translator: agent
reviewed_by: ""
---

- $f$ đạt cực đại địa phương tại $c$ khi $f(x) \le f(c)$ với mọi $x$ gần $c$ (@def:local-maximum). Nếu $f$ khả vi tại một điểm cực trị địa phương $c$ là điểm trong, thì $f'(c) = 0$ (@thm:fermat-extremum). Giá trị lớn nhất của một hàm liên tục trên $[a, b]$ đạt tại một đầu mút hoặc tại một điểm tới hạn.
- Định lý Rolle: nếu $f$ liên tục trên $[a, b]$, khả vi trên $(a, b)$ và $f(a) = f(b)$, thì $f'(c) = 0$ với một $c \in (a, b)$ nào đó (@thm:rolle).
- Định lý giá trị trung bình: với cùng các giả thiết nhưng bỏ $f(a) = f(b)$, ta có $f(b) - f(a) = f'(c)(b - a)$ với một $c \in (a, b)$ nào đó (@thm:mean-value). Dạng Cauchy là $\big(f(b) - f(a)\big) g'(c) = \big(g(b) - g(a)\big) f'(c)$ (@thm:cauchy-mean-value).
- Trên một khoảng: $f' = 0$ cho một hàm hằng (@prop:zero-derivative-constant); $f' \ge 0$ cho một hàm tăng và $f' > 0$ cho một hàm tăng ngặt (@prop:derivative-sign-monotone); $|f'| \le M$ cho $|f(x) - f(y)| \le M|x - y|$ (@prop:mvt-lipschitz).
- Một đạo hàm nhận mọi giá trị nằm giữa hai giá trị của nó (@prop:darboux), nên nó không có bước nhảy (@cor:mvt-no-jump).
- Quy tắc L'Hôpital: nếu $f(x) \to 0$ và $g(x) \to 0$ và $f'(x)/g'(x) \to L$, thì $f(x)/g(x) \to L$ (@thm:lhopital). Phải kiểm tra các giả thiết trước mỗi lần dùng.
- $f$ lồi khi đồ thị của nó nằm phía dưới mỗi dây cung (@def:convex-function). Một hàm khả vi $f$ lồi khi và chỉ khi $f'$ tăng, và một hàm khả vi hai lần $f$ lồi khi và chỉ khi $f'' \ge 0$ (@prop:convex-second-derivative). Bất đẳng thức Jensen chặn giá trị của $f$ tại một trung bình bởi trung bình của các giá trị (@prop:jensen-finite).
- Để phác họa một đồ thị, hãy tìm miền xác định, các không điểm, dấu của $f'$ và $f''$, các cực trị, các điểm uốn (@def:mvt-inflection-point) và dáng điệu ở các đầu mút.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f'$ | đạo hàm của $f$; dấu của nó cho biết những nơi $f$ đi lên và đi xuống | @sec:mvt-consequences |
| $f''$ | đạo hàm cấp hai của $f$; dấu của nó cho biết những nơi $f$ lồi và lõm | @sec:mvt-convex |
