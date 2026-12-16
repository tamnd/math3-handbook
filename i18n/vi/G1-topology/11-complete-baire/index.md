---
title: Không gian mêtric đầy đủ và định lý phạm trù Baire
source: content/G1-topology/11-complete-baire/index.md
source_hash: "afc0deef"
translator: agent
reviewed_by: ""
---

N3 đã chứng minh định lý phạm trù Baire cho các không gian mêtric đầy đủ. Tính đầy đủ là một tính chất của mêtric, và một không gian tôpô có nhiều mêtric tương thích. Chương này hỏi những không gian nào có một mêtric tương thích đầy đủ, và những không gian tôpô nào có kết luận của định lý Baire. Các câu trả lời dẫn tới các không gian Ba Lan, các không gian của lý thuyết tập mô tả. Mô hình của chúng là không gian mọi dãy số tự nhiên, một cây trong đó mỗi điểm là một nhánh vô hạn (@fig:cplt-opening).

::: figure fig:cplt-opening {fig=g1-cplt-opening width=0.9}
Cây các dãy hữu hạn các số tự nhiên. Mỗi nút $s$ có các nút con $s0, s1, s2, \dots$, và hình chỉ vẽ một vài nút trong số đó. Một đường đi vô hạn từ gốc, như đường đậm $1, 0, 2, \dots$, là một điểm $x$ của $\mathbb{N}^{\mathbb{N}}$. Các điểm có đường đi qua nút $s = (1, 0)$ tạo thành một tập mở $N_s$.
:::

Mục 1 chỉ ra rằng tính đầy đủ không phải là một tính chất tôpô và đặt tên cho các không gian khả mêtric đầy đủ. Mục 2 tìm chúng trong các không gian con của một không gian đầy đủ: chúng là các tập $G_\delta$. Mục 3 đưa vào các không gian Ba Lan và chỉ ra rằng mỗi không gian như vậy là một ảnh liên tục của $\mathbb{N}^{\mathbb{N}}$. Mục 4 chứng minh định lý Baire cho các không gian Hausdorff compact địa phương, những không gian không nhất thiết khả mêtric. Mục 5 đưa ra cấu trúc trong đó dãy Cauchy có nghĩa mà không cần mêtric, đó là không gian đều.

## Mục tiêu

Sau chương này bạn có thể:

- chỉ ra rằng hai không gian mêtric đồng phôi có thể khác nhau về tính đầy đủ, và quyết định một không gian có khả mêtric đầy đủ không;
- chứng minh rằng các không gian con khả mêtric đầy đủ của một không gian mêtric đầy đủ là các tập $G_\delta$ của nó;
- làm việc với không gian $\mathbb{N}^{\mathbb{N}}$, các tập trụ và cây của nó, và ánh xạ nó lên mỗi không gian Ba Lan;
- chứng minh định lý phạm trù Baire cho các không gian Hausdorff compact địa phương và dùng nó bên ngoài các không gian mêtric;
- định nghĩa không gian đều, lân cận đều và bộ lọc Cauchy, và tìm cấu trúc đều của một không gian mêtric và của một nhóm tôpô.

## Kiến thức cần có

Từ N3, bạn cần không gian mêtric đầy đủ, định lý giao Cantor và định lý phạm trù Baire (@def:cmpl-complete, @thm:cmpl-cantor-intersection, @thm:baire-category, @def:baire-space, @def:baire-g-delta, @prop:baire-rationals). Từ các Chương 5, 6 và 10, bạn cần tính compact địa phương, compact hóa một điểm, tính chính quy và tính khả mêtric (@def:tcpt-locally-compact, @thm:tcpt-one-point, @thm:sax-compact-normal, @def:metz-metrizable, @thm:metz-countable-product). Mục 5 dùng các bộ lọc của Chương 8 và các nhóm tôpô của Chương 3 (@def:fil-filter-limit, @def:spq-topological-group).
