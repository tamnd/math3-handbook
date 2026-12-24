---
title: Tóm tắt
source: content/F6-category-theory/05-limits/summary.md
source_hash: "257c57a4"
translator: agent
reviewed_by: ""
---

- Một vật cuối có đúng một cấu xạ từ mỗi vật, và một vật đầu có đúng một cấu xạ đến mỗi vật. Hai vật cuối đẳng cấu với nhau bởi đúng một đẳng cấu (@prop:lim-terminal-unique).
- Một tích của $X$ và $Y$ là một vật có hai phép chiếu sao cho mọi cặp cấu xạ đều phân tích qua chúng một cách duy nhất, và đối tích là khái niệm đối ngẫu (@def:lim-product). Các tích là tích trực tiếp của các tập, nhóm, vành và không gian. Các đối tích là hợp rời, tổng trực tiếp của các nhóm abel và tích tự do của các nhóm (@ex:lim-coproducts).
- Một bộ cân bằng của $f, g \colon X \to Y$ là cấu xạ phổ dụng $e$ với $f \circ e = g \circ e$, và bộ đối cân bằng là khái niệm đối ngẫu (@def:lim-equalizer). Hạt nhân của một đồng cấu là một bộ cân bằng (@prop:lim-kernel-equalizer), và tập thương, nhóm thương và không gian thương là các bộ đối cân bằng (@ex:lim-coequalizers).
- Một hình vuông tích thớ làm cho tích thớ $X \times_Z Y$ có tính phổ dụng, và một hình vuông đối tích thớ dán hai vật dọc theo một vật thứ ba (@def:lim-pullback). Các hình vuông tích thớ ghép được với nhau (@prop:lim-pasting), và kéo lùi của một đơn cấu là một đơn cấu (@prop:lim-mono-pullback). Tổng nêm, không gian dán và tích tự do hợp nhất là các đối tích thớ (@ex:lim-pushouts).
- Một biểu đồ là một hàm tử $D \colon J \to \mathcal{C}$ từ một phạm trù nhỏ (@def:lim-diagram). Một nón trên nó là một họ cấu xạ giao hoán với $D$ (@def:lim-cone), và một giới hạn là một nón cuối (@def:lim-limit). Giới hạn là duy nhất sai khác một đẳng cấu duy nhất (@thm:lim-unique). Trong $\mathsf{Set}$, giới hạn là tập các họ tương thích, và đối giới hạn là một thương của hợp rời (@prop:lim-set). Các số nguyên $p$-adic là giới hạn của các vành $\mathbb{Z}/p^n$.
- Mọi giới hạn đều là một bộ cân bằng của hai cấu xạ giữa các tích (@thm:lim-products-equalizers). Vậy $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Mod}_R$, $\mathsf{Ring}$ và $\mathsf{Top}$ là đầy đủ, và $\mathsf{Top}$ dùng tôpô đầu và tôpô cuối (@thm:lim-top). Một tập sắp thứ tự bộ phận là đầy đủ đúng khi nó là một dàn đầy đủ (@prop:lim-complete-lattice). Phạm trù các trường không có tích của $\mathbb{F}_2$ và $\mathbb{F}_3$ (@prop:lim-fields).
- Một hàm tử có thể bảo toàn, phản ánh hoặc tạo giới hạn (@def:lim-preserves). Các hàm tử Hom bảo toàn giới hạn (@thm:lim-hom-preserves). Hàm tử quên $\mathsf{Grp} \to \mathsf{Set}$ tạo giới hạn (@prop:lim-grp-creates) nhưng không bảo toàn đối tích. Hàm tử quên $\mathsf{Top} \to \mathsf{Set}$ bảo toàn giới hạn và đối giới hạn nhưng không tạo loại nào trong hai loại đó. Giới hạn trong một phạm trù hàm tử được tính tại từng vật (@thm:lim-pointwise), và giới hạn giao hoán với giới hạn (@cor:lim-commute).
- Một phạm trù lọc có cận trên cho các vật và cho các cấu xạ song song (@def:lim-filtered). Trong một đối giới hạn lọc của các tập, hai phần tử bằng nhau khi chúng trở nên bằng nhau ở một giai đoạn sau (@prop:lim-filtered-set). Các số hữu tỉ và nhóm Prüfer là các đối giới hạn lọc. Các đối giới hạn lọc của tập giao hoán với các giới hạn hữu hạn (@thm:lim-filtered-commute), và các giả thiết là cần thiết.
- Gói `finlim` tính giới hạn của các biểu đồ hữu hạn gồm các tập hữu hạn dưới dạng các họ tương thích, tính đối giới hạn bằng union-find, và kiểm tra tính chất phổ dụng của một nón bằng cách thử mọi nón có một đỉnh cho trước.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle f, g \rangle$ | cấu xạ vào một tích có các thành phần $f$ và $g$ | @sec:lim-products |
| $[f, g]$ | cấu xạ ra từ một đối tích có các thành phần $f$ và $g$ | @sec:lim-products |
| $X \times_Z Y$ | tích thớ của hai ánh xạ $f$ từ $X$ đến $Z$ và $g$ từ $Y$ đến $Z$, đỉnh của một hình vuông tích thớ | @sec:lim-pullbacks |
| $B \sqcup_A C$ | đối tích thớ của hai ánh xạ $f$ từ $A$ đến $B$ và $g$ từ $A$ đến $C$, phép dán $B$ và $C$ dọc theo $A$ | @sec:lim-pullbacks |
| $\lim D$ | giới hạn của một biểu đồ $D$ | @sec:lim-general |
| $\operatorname{colim} D$ | đối giới hạn của một biểu đồ $D$ | @sec:lim-general |
