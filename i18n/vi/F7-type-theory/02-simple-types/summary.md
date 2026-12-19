---
title: Tóm tắt
source: content/F7-type-theory/02-simple-types/summary.md
source_hash: "dd2ccce7"
translator: agent
reviewed_by: ""
---

- Phép tự áp dụng làm cho phép tính không định kiểu không dùng được làm một logic (@sec:stlc-why); các kiểu đơn giản loại bỏ nó.
- Các kiểu đơn giản được dựng từ các nguyên tử bằng $\to$ (@def:stlc-type). Các quy tắc var, ${\to}\mathrm{I}$ và ${\to}\mathrm{E}$ suy dẫn các phán đoán $\Gamma \vdash M : A$ (@def:stlc-context, @def:stlc-typing, @fig:stlc-rules), theo phong cách Church hoặc Curry (@fig:stlc-church-curry), và `Check` dựng các phép suy dẫn (@alg:stlc-check).
- Phép định kiểu có phép làm yếu, bổ đề sinh và, theo phong cách Church, tính duy nhất của kiểu (@prop:stlc-weakening, @prop:stlc-generation, @prop:stlc-unique-type). Không hạng thức định kiểu được nào chứa $x x$ (@prop:stlc-no-omega). Các bước β giữ nguyên kiểu (@prop:stlc-substitution, @thm:stlc-subject-reduction); các phép khai triển β thì không nhất thiết.
- Các kiểu của một hạng thức thuần là các nghiệm của các phương trình kiểu của nó (@prop:stlc-equations). Phép hợp nhất của Robinson giải chúng hoặc thất bại ở phép kiểm tra xuất hiện (@alg:stlc-infer, @prop:stlc-unification, @fig:stlc-unification), nên mọi hạng thức định kiểu được đều có một kiểu chính (@def:stlc-unifier, @thm:stlc-principal).
- Một bước chỉ tạo ra các redex có bậc nhỏ hơn (@def:stlc-degree, @lem:stlc-created), nên mọi hạng thức có kiểu đều có một dạng chuẩn tắc (@thm:stlc-weak-normalization, @alg:stlc-normalize, @fig:stlc-degrees), có thể sau một tháp lũy thừa các bước (@eq:stlc-tower-lower, @fig:stlc-tower).
- Các hạng thức khả quy của Tait thỏa mãn CR1 tới CR3 (@def:stlc-reducible, @fig:stlc-reducibility, @prop:stlc-reducible-sn), và với @lem:stlc-abstraction mọi hạng thức có kiểu đều khả quy (@thm:stlc-tait), nên chuẩn hóa mạnh (@thm:stlc-strong-normalization).
- Tại $N$ các hạng thức chuẩn tắc đóng là các số Church và $\lambda f.f$ (@lem:stlc-closed-normal). Các hàm định nghĩa được là các đa thức mở rộng (@fig:stlc-numerals, @thm:stlc-schwichtenberg), nên hàm số liền trước không định nghĩa được (@prop:stlc-no-predecessor), và phép tính không thể thông dịch chính nó tại $N$ (@prop:stlc-no-interpreter).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $o$, $o'$ | các kiểu cơ sở | @sec:stlc-rules |
| $A \to B$ | kiểu của các hàm từ $A$ tới $B$ | @sec:stlc-rules |
| $\Gamma \vdash M : A$ | hạng thức $M$ có kiểu $A$ trong ngữ cảnh $\Gamma$ | @sec:stlc-rules |
| $\operatorname{dom}(\Gamma)$ | các biến của ngữ cảnh $\Gamma$ | @sec:stlc-rules |
| $\lvert M \rvert$ | bản xóa kiểu của một hạng thức phong cách Church, hạng thức thuần của nó | @sec:stlc-rules |
| $A \times B$, $A + B$ | tích và tổng của hai kiểu | @sec:stlc-rules |
| $\tau(M)$, $E(M)$ | kiểu có biến và các phương trình của một hạng thức thuần | @sec:stlc-inference |
| $\delta(A)$ | bậc của một kiểu, chiều cao của nó | @sec:stlc-weak |
| $N_A$ | kiểu $(A \to A) \to A \to A$ của các số Church tại $A$; $N$ là $N_o$ | @sec:stlc-weak |
| $2 \uparrow\uparrow k$ | tháp gồm $k$ số hai | @sec:stlc-weak |
| $\mathrm{Red}_A$ | các hạng thức khả quy kiểu $A$ | @sec:stlc-tait |
| $M[\vec{x} := \vec{N}]$ | phép thế đồng thời | @sec:stlc-tait |
| $\overline{n}_A$ | số Church của $n$ tại kiểu $A$ | @sec:stlc-expressive |
