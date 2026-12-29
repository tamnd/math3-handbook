---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/summary.md
source_hash: "11ba48f2"
translator: agent
reviewed_by: ""
---

- Lý thuyết kiểu này có hai loại đẳng thức. Một phán đoán $a \equiv b : A$ được kiểm tra bằng phép tính và không cần chứng minh. Một kiểu đồng nhất $a =_A b$ là một kiểu, và các phần tử của nó là các chứng minh có thể khác nhau (@fig:mltt-swap, @fig:mltt-judgements).
- Mỗi kiểu của chương này có các hàm tạo, một hàm khử và các quy tắc tính theo phán đoán (@def:mltt-computation-rule). Các kiểu Π có β và η là phán đoán (@eq:mltt-beta-eta). Các kiểu Σ có các phép chiếu, và quy tắc η của chúng chỉ đúng sai khác một đường (@prop:mltt-sigma-eta, @fig:mltt-sigma).
- Từ $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$ và $A + B$ ta được các kiểu hữu hạn $\mathrm{Fin}(n)$ bằng đệ quy theo $n$ (@def:mltt-finite-types). Phép cộng trên $\mathbb{N}$ cho $n + 0 \equiv n$, nhưng $0 + n = n$ cần một chứng minh bằng quy nạp (@ex:mltt-two-plus-two, @ex:mltt-zero-plus).
- Các số nguyên có ba hàm tạo, nhờ đó mỗi số nguyên có đúng một dạng chuẩn tắc. Hàm liền sau và hàm liền trước là nghịch đảo của nhau, sai khác một đường (@def:mltt-integers, @prop:mltt-int-successor, @fig:mltt-integers).
- Các vũ trụ $\mathcal{U}_0 : \mathcal{U}_1 : \cdots$ là tích lũy và đóng dưới các phép tạo kiểu, và không vũ trụ nào chứa chính nó (@fig:mltt-universes). Nhờ một họ vào một vũ trụ, ta có một hàm $(0_{\mathbf{2}} = 1_{\mathbf{2}}) \to \mathbf{0}$ (@prop:mltt-true-false).
- Quy nạp đường J dựng một hàm trên mọi bộ ba $(x, y, p)$ từ giá trị của nó tại $(x, x, \mathrm{refl}_x)$ (@eq:mltt-j-rule, @fig:mltt-j). Quy nạp đường có gốc cố định một đầu mút, và suy ra được từ J mà không cần vũ trụ lớn hơn (@thm:mltt-based-induction, @fig:mltt-based).
- Phép quy nạp đường cho “mỗi vòng $q : x = x$ là $\mathrm{refl}_x$” thất bại, vì động cơ $p = \mathrm{refl}_x$ với $p : x = y$ không phải là một kiểu. Tiên đề K không phải là một quy tắc của cuốn sách này.
- Bảng của @sec:mltt-axioms cố định lý thuyết kiểu của cuốn sách, một lần cho tất cả. Nó đưa ra các quy tắc, tiên đề duy nhất là tính đơn trị, các lược đồ quy tắc cho các kiểu quy nạp bậc cao, và những gì không bao giờ được giả thiết. Một chứng minh không dùng tiên đề nào thì tính được.
- Mệnh đề là kiểu: $\neg A$ là $A \to \mathbf{0}$, và “có” là một kiểu Σ giữ lại vật làm chứng của nó. Phép chọn trong lý thuyết kiểu (@thm:mltt-choice-map) và $\neg\neg(A + \neg A)$ (@prop:mltt-double-negation) không cần tiên đề nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \equiv b$ | $a$ và $b$ bằng nhau theo phán đoán: chúng được tính thành cùng một hạng thức | @sec:mltt-judgements |
| $\mathcal{U}$, $\mathcal{U}_i$ | một vũ trụ, vũ trụ ở cấp $i$ | @sec:mltt-universes |
| $\prod_{x : A} B(x)$, $\Pi(x : A)\, B(x)$ | kiểu của các hàm phụ thuộc với $f(x) : B(x)$ với mỗi $x : A$ | @sec:mltt-pi-sigma |
| $\sum_{x : A} B(x)$, $\Sigma(x : A)\, B(x)$ | kiểu của các cặp phụ thuộc $(a, b)$ với $a : A$ và $b : B(a)$ | @sec:mltt-pi-sigma |
| $\mathrm{pr}_1$, $\mathrm{pr}_2$ | phép chiếu thứ nhất và phép chiếu thứ hai của một kiểu Σ | @sec:mltt-pi-sigma |
| $\mathrm{ind}_T$ | hàm khử của kiểu $T$ | @sec:mltt-pi-sigma |
| $\mathbf{0}$ | kiểu rỗng, không có hàm tạo nào | @sec:mltt-data |
| $\mathbf{1}$, $\star$ | kiểu đơn vị và hàm tạo duy nhất của nó | @sec:mltt-data |
| $\mathbf{2}$, $0_{\mathbf{2}}$, $1_{\mathbf{2}}$ | kiểu của các giá trị Boole và hai hàm tạo của nó | @sec:mltt-data |
| $A + B$, $\mathrm{inl}$, $\mathrm{inr}$ | tổng của $A$ và $B$ và hai hàm tạo của nó | @sec:mltt-data |
| $\mathrm{Fin}$ | kiểu hữu hạn $\mathrm{Fin}(n)$ có $n$ phần tử, bằng đệ quy theo $n$ | @sec:mltt-data |
| $\mathbb{N}$, $\mathrm{succ}$ | kiểu của các số tự nhiên, với các hàm tạo $0$ và $\mathrm{succ}$ | @sec:mltt-data |
| $\mathbb{Z}$, $\mathrm{zero}$, $\mathrm{pos}$, $\mathrm{neg}$ | các số nguyên, trong đó $\mathrm{pos}(n)$ là $n + 1$ và $\mathrm{neg}(n)$ là $-(n + 1)$ | @sec:mltt-data |
| $=_A$, $=$ | kiểu đồng nhất, như trong $x =_A y$ hay $x = y$, có các phần tử là các đường | @sec:mltt-identity |
| $\mathrm{refl}_a$ | đường hằng tại $a$, một phần tử của $a = a$ | @sec:mltt-identity |
| $\mathrm{J}_C$ | quy nạp đường với động cơ $C$ | @sec:mltt-identity |
| $\neg A$ | phủ định $A \to \mathbf{0}$ của $A$ | @sec:mltt-logic |
