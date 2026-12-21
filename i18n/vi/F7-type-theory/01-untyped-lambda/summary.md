---
title: Tóm tắt
source: content/F7-type-theory/01-untyped-lambda/summary.md
source_hash: "f6d426c1"
translator: agent
reviewed_by: ""
---

- $\lambda x.M$ của Church là hàm có giá trị $M$ tại $x$, và $F A$ áp dụng $F$ cho $A$ (@sec:ulc-rules). Một hàm nhiều đối số là một hàm một đối số có các giá trị là các hàm. Phép tính thuần chỉ giữ các biến, phép áp dụng và $\lambda$, và quy tắc tính toán duy nhất của nó, β, đặt đối số vào chỗ biến ràng buộc.
- Các λ-hạng thức thuần là các cây dựng từ các biến bằng phép áp dụng và phép trừu tượng hóa (@def:ulc-term, @fig:ulc-tree). $\operatorname{FV}(M)$ là tập các biến tự do của $M$ (@def:ulc-free-variables). Các hạng thức chỉ khác nhau ở tên của các biến ràng buộc là tương đương α, và được coi là bằng nhau (@def:ulc-alpha, @prop:ulc-alpha).
- Phép thế $M[x := N]$ thay các lần xuất hiện tự do của $x$ bằng $N$, và đổi tên một $\lambda$ có thể bắt một biến tự do của $N$ (@def:ulc-substitution, @fig:ulc-capture). Hai phép thế có thể đổi chỗ cho nhau theo bổ đề thế khi $x \notin \operatorname{FV}(L)$ (@thm:ulc-substitution-lemma).
- Với chỉ số de Bruijn, một biến ràng buộc là số nút $\lambda$ giữa nó và toán tử ràng buộc của nó (@def:ulc-de-bruijn, @fig:ulc-de-bruijn). Phép dịch chuyển và phép thế trên chỉ số không cần đổi tên (@def:ulc-shift, @alg:ulc-subst, @prop:ulc-shift). Hai hạng thức tương đương α đúng khi các phép dịch của chúng bằng nhau, và phép thế giao hoán với phép dịch (@alg:ulc-parse, @thm:ulc-de-bruijn). Nhân kiểm tra của Lean lưu các biến ràng buộc theo cách này.
- Phép rút gọn β co $(\lambda x.M) N$ thành $M[x := N]$ ở bất kỳ đâu trong một hạng thức, và phép rút gọn η co $\lambda x.M x$ thành $M$ khi $x \notin \operatorname{FV}(M)$ (@def:ulc-beta-eta). Một hạng thức là chuẩn hóa yếu nếu nó có một dạng chuẩn tắc và chuẩn hóa mạnh nếu nó không có phép rút gọn vô hạn nào (@def:ulc-normalizing). $\Omega$ không có dạng chuẩn tắc, và $(\lambda x.y)\,\Omega$ có một dạng chuẩn tắc và một phép rút gọn vô hạn (@prop:ulc-omega, @fig:ulc-omega).
- Một quan hệ là hợp lưu khi các dãy bước của nó có tính chất kim cương (@def:ulc-confluent). Các bước β không có tính chất kim cương, kể cả khi cho phép không bước nào (@prop:ulc-diamond-fails, @fig:ulc-diamond). Phép rút gọn song song có tính chất đó (@def:ulc-parallel, @lem:ulc-parallel), vì mọi kết quả rút gọn song song của $M$ đạt tới khai triển đầy đủ $M^*$ trong một bước song song (@def:ulc-development, @thm:ulc-triangle, @fig:ulc-development, @fig:ulc-triangle). Cùng với bổ đề lát gạch (@lem:ulc-tiling), điều này chứng minh định lý Church-Rosser (@thm:ulc-church-rosser). Vậy một hạng thức có nhiều nhất một dạng chuẩn tắc, và phép tính là phi mâu thuẫn (@prop:ulc-unique-normal-form). η cũng hợp lưu (@prop:ulc-eta-confluent).
- Thứ tự chuẩn tắc co redex trái nhất, và thứ tự áp dụng co redex trong cùng trái nhất (@alg:ulc-reduce, @fig:ulc-strategies). Thứ tự chuẩn tắc đạt tới dạng chuẩn tắc mỗi khi có một dạng chuẩn tắc (@thm:ulc-normalization), còn thứ tự áp dụng có thể chạy mãi mãi trên một đối số mà hàm xóa đi. `whnf` của Lean dừng tại dạng chuẩn tắc đầu yếu, và `#reduce` đi tiếp tới dạng chuẩn tắc.
- Phép tính không định kiểu tính được mọi hàm tính được, với các số Church và tổ hợp tử điểm bất động $Y$. Vì vậy một số hạng thức không có dạng chuẩn tắc, và một logic dựng trên phép tính này, như hệ năm 1932 của Church, là mâu thuẫn (xem mục Liên kết ở cuối chương này). Các kiểu, từ Chương 2 trở đi, là cách chữa.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{FV}(M)$ | tập các biến tự do của một λ-hạng thức | @sec:ulc-terms |
| $M[x := N]$ | hạng thức $M$ với $N$ đặt vào chỗ các lần xuất hiện tự do của $x$, đổi tên các biến ràng buộc để tránh bắt biến | @sec:ulc-substitution |
| $\ulcorner M \urcorner$ | phép dịch một hạng thức có tên sang chỉ số de Bruijn | @sec:ulc-de-bruijn |
| $\mathrm{shift}^d_c(M)$ | hạng thức với $d$ được cộng vào mỗi chỉ số của $M$ lớn hơn hoặc bằng $c$ | @sec:ulc-de-bruijn |
| $M \to_\beta N$ | một bước rút gọn β | @sec:ulc-beta-eta |
| $M \twoheadrightarrow_\beta N$ | phép rút gọn β trong không hoặc nhiều bước | @sec:ulc-beta-eta |
| $M \to_\eta N$ | một bước rút gọn η | @sec:ulc-beta-eta |
| $M \twoheadrightarrow_\eta N$ | phép rút gọn η trong không hoặc nhiều bước | @sec:ulc-beta-eta |
| $M \twoheadrightarrow_{\beta\eta} N$ | phép rút gọn βη trong không hoặc nhiều bước | @sec:ulc-beta-eta |
| $\mathrm{SN}$ | tập các hạng thức chuẩn hóa mạnh | @sec:ulc-beta-eta |
| $\nu(M)$ | độ dài của phép rút gọn dài nhất của một hạng thức chuẩn hóa mạnh | @sec:ulc-beta-eta |
| $M \Rightarrow N$ | phép rút gọn song song, co một tập redex bất kỳ cùng một lúc | @sec:ulc-confluence |
| $M^*$ | khai triển đầy đủ của $M$, với mọi redex của $M$ được co | @sec:ulc-confluence |
