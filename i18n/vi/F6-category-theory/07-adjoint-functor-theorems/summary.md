---
title: Tóm tắt
source: content/F6-category-theory/07-adjoint-functor-theorems/summary.md
source_hash: "6b8dc006"
translator: agent
reviewed_by: ""
---

- Một hàm tử bảo toàn giới hạn không nhất thiết có liên hợp trái. Hàm tử từ $\mathsf{Ord}^{\mathrm{op}}$ đến phạm trù có một vật và hàm tử quên của các đại số Boole đầy đủ thất bại vì lý do về cỡ (@sec:aft-question, @thm:aft-gaifman-hales).
- Một phạm trù đầy đủ có một tập đầu yếu thì có một vật đầu, nhờ một tích và một bộ cân bằng chung (@thm:aft-initial). Một phạm trù nhỏ đầy đủ là một tiền thứ tự (@thm:aft-freyd-preorder).
- Một liên hợp trái tại $X$ là một vật đầu của phạm trù dấu phẩy $(X \downarrow G)$ (@lem:aft-comma-initial), và phạm trù này đầy đủ khi $G$ bảo toàn giới hạn (@lem:aft-comma-complete).
- Định lý hàm tử liên hợp tổng quát: một hàm tử từ một phạm trù đầy đủ có một liên hợp trái khi và chỉ khi nó bảo toàn giới hạn và thỏa mãn điều kiện tập nghiệm (@thm:aft-general). Với các tập sắp thứ tự bộ phận, đây là công thức của @alg:aft-poset.
- Một cận về cỡ của các vật được sinh ra cho ta các tập nghiệm. Từ đó có nhóm tự do, abel hóa và môđun tự do (@prop:aft-free-group, @prop:aft-abelianization), và compact hóa Stone-Čech qua cận $2^{2^{|D|}}$ cho một không gian Hausdorff có một tập trù mật $D$ (@prop:aft-stone-cech).
- Một phạm trù đầy đủ, lũy thừa tốt, có một tập đối tách thì có một vật đầu (@lem:aft-special-initial). Từ đó suy ra định lý hàm tử liên hợp đặc biệt: một hàm tử từ một phạm trù như vậy có một liên hợp trái khi và chỉ khi nó bảo toàn giới hạn (@thm:aft-special). Đoạn $[0, 1]$ là một vật đối tách của các không gian Hausdorff compact, và các nhóm không có tập đối tách (@prop:aft-grp-no-coseparator).
- Một hàm tử đến $\mathsf{Set}$ trên một phạm trù đầy đủ là biểu diễn được khi và chỉ khi nó bảo toàn giới hạn và có một tập nghiệm tại một điểm (@thm:aft-representable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(X \downarrow G)$ | phạm trù dấu phẩy của các cấu xạ từ $X$ đến các giá trị của một hàm tử $G$ | @sec:aft-general |
| $\operatorname{Sub}(X)$ | các vật con của một vật $X$ | @sec:aft-special |
