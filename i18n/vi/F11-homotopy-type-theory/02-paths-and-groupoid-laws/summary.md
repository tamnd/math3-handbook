---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/summary.md
source_hash: "90238a73"
translator: agent
reviewed_by: ""
---

- Ta hợp thành và lấy nghịch đảo các đường nhờ quy nạp đường (@def:pths-concatenation). Ở đây $p \bullet \mathrm{refl} \equiv p$ đúng theo định nghĩa, còn $\mathrm{lu}$ và $\mathrm{assoc}$ là các đường (@pit:pths-book-concatenation). Chúng thỏa mãn luật ngũ giác (@prop:pths-pentagon), và các đường có luật giản ước (@prop:pths-cancel).
- Các ánh xạ tác động lên đường (@prop:pths-ap-laws, @def:pths-apd). Một đồng luân là một họ các đường, không phải là một đường (@def:pths-homotopy), và nó có một hình vuông tự nhiên (@prop:pths-naturality, @cor:pths-homotopy-id).
- Phép vận chuyển tương thích với hợp thành (@prop:pths-transport-laws). Một đường nằm trên một đường thì nằm trong thớ cuối (@def:pths-over). Trong một họ các đường, phép vận chuyển là phép liên hợp (@thm:pths-transport-paths).
- Một đường trong một kiểu $\Sigma$ là một đường cùng với một đường nằm trên nó (@thm:pths-sigma-paths). Vận chuyển một hàm cũng là lấy liên hợp của nó (@prop:pths-transport-functions).
- Nhờ không gian vòng (@def:pths-pointed, @def:pths-loops), phép ghép râu (@def:pths-whiskering) và các hợp thành ngang (@lem:pths-interchange), ta chứng minh được rằng các 2-vòng giao hoán với nhau (@thm:pths-eckmann-hilton, @prop:pths-eckmann-hilton-sets).
- Các mã cho phép tính kiểu đồng nhất trong sáu bước (@def:pths-codes, @lem:pths-encode-decode), với các kiểu tổng (@thm:pths-coproduct) và với $\mathbb{N}$ (@prop:pths-nat-codes).
- Một grupoit tác động có các thành phần là các quỹ đạo và các nhóm vòng là các nhóm con ổn định (@prop:pths-action-groupoid). Nó là một hình ảnh và không chứng minh định lý nào của lý thuyết kiểu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p \bullet q$ | phép nối của các đường $p$ và $q$, trước hết $p$ rồi $q$ | @sec:pths-concatenation |
| $p^{-1}$ | nghịch đảo của đường $p$ | @sec:pths-concatenation |
| $\mathrm{lu}_q$ | luật đơn vị bên trái $\mathrm{refl} \bullet q = q$ | @sec:pths-concatenation |
| $\mathrm{assoc}_{p,q,r}$ | đường kết hợp $p \bullet (q \bullet r) = (p \bullet q) \bullet r$ | @sec:pths-concatenation |
| $\mathrm{ap}_f(p)$ | tác động của hàm $f$ lên đường $p$ | @sec:pths-action |
| $\mathrm{apd}_f(p)$ | tác động phụ thuộc của $f$ lên đường $p$ | @sec:pths-action |
| $f \sim g$ | kiểu các đồng luân từ $f$ tới $g$ | @sec:pths-action |
| $p_*(u)$ | kết quả vận chuyển $u$ dọc theo $p$ | @sec:pths-transport |
| $(u =^P_p v)$ | kiểu các đường nằm trên $p$ từ $u$ tới $v$ trong họ $P$ | @sec:pths-transport |
| $A \simeq B$ | kiểu các tương đương từ $A$ tới $B$ | @sec:pths-sigma |
| $\mathrm{pair}^{=}$ | ánh xạ từ một đường và một đường nằm trên nó tới một đường trong một kiểu $\Sigma$ | @sec:pths-sigma |
| $\mathcal{U}_\bullet$ | kiểu các kiểu có điểm gốc | @sec:pths-loops |
| $\Omega(A, a)$ | không gian vòng của kiểu có điểm gốc $(A, a)$ | @sec:pths-loops |
| $\Omega^n(A, a)$ | không gian vòng bậc $n$ của $(A, a)$ | @sec:pths-loops |
| $\Omega(f)$ | ánh xạ bảo toàn điểm gốc giữa các không gian vòng, cảm sinh bởi một ánh xạ bảo toàn điểm gốc $f$ | @sec:pths-loops |
| $\alpha \bullet_r r$ | phép ghép râu bên phải của 2-đường $\alpha$ với đường $r$ | @sec:pths-loops |
| $q \bullet_l \beta$ | phép ghép râu bên trái của 2-đường $\beta$ với đường $q$ | @sec:pths-loops |
| $\alpha \star \beta$ | hợp thành ngang của các 2-đường $\alpha$ và $\beta$ | @sec:pths-loops |
| $\alpha \star' \beta$ | hợp thành ngang thứ hai của các 2-đường $\alpha$ và $\beta$ | @sec:pths-loops |
| $X /\!\!/ G$ | grupoit tác động của một nhóm $G$ tác động lên một tập $X$ | @sec:pths-groupoid-models |
