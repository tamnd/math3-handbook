---
title: "Tương quan"
source: content/S22-statistics/06-correlation/index.md
source_hash: "3e613a54"
translator: agent
reviewed_by: ""
---

Một cửa hàng bán đồ uống lạnh. Vào những ngày nóng, cửa hàng bán được nhiều hơn. Mối liên hệ giữa nhiệt độ và số đồ uống bán được mạnh đến mức nào? @fig:crr-opening cho thấy số liệu giả định của 12 ngày. Mỗi ngày là một điểm: nhiệt độ cao nhất theo chiều ngang và số đồ uống bán được theo chiều dọc.

::: figure fig:crr-opening {fig=s22-crr-opening width=0.6}
Nhiệt độ cao nhất và số đồ uống lạnh bán được trong 12 ngày giả định. Các điểm đi lên từ trái sang phải và nằm gần một đường thẳng.
:::

Các điểm đi lên từ trái sang phải và nằm gần một đường thẳng. Một cửa hàng thứ hai cũng có thể bán được nhiều đồ uống hơn vào ngày nóng, nhưng các điểm của nó có thể nằm xa mọi đường thẳng. Ta cần một con số cho biết các điểm gần một đường thẳng đến mức nào, và đường thẳng đó đi lên hay đi xuống. Chương này xây dựng con số đó, hệ số tương quan $r$, từ các điểm z của Chương 5. Với 12 ngày trong hình, $r = 0.97$.

::: note {for=teachers}
Mục 1 mô tả hình dạng của một biểu đồ phân tán bằng lời: hướng, dạng và độ mạnh. Mục 2 định nghĩa $r$ là trung bình của các tích điểm z và đưa ra công thức thứ hai để tính tay. Mục 3 chứng minh rằng $-1 \le r \le 1$, rằng $r = \pm 1$ khi và chỉ khi các điểm nằm trên một đường thẳng, và rằng việc đổi đơn vị không làm thay đổi $r$. Mục 4 cho thấy những gì $r$ không nhìn thấy: đường cong, những điểm đơn lẻ nằm xa và trung bình của các nhóm. Mục 5 bàn về lý do một tương quan không chứng minh được quan hệ nhân quả. Học sinh thường hiểu $r = 0.5$ là “một nửa số điểm nằm trên đường thẳng”. Hãy yêu cầu các em vẽ một đám mây điểm có $r = 0.5$ và so sánh với @fig:crr-strength.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. mô tả một biểu đồ phân tán theo hướng, dạng và độ mạnh của nó;
2. tính hệ số tương quan $r$ của một danh sách ngắn các cặp số bằng điểm z hoặc bằng công thức thứ hai;
3. chứng minh rằng $r$ nằm giữa $-1$ và 1, rằng $r = \pm 1$ khi và chỉ khi các điểm nằm trên một đường thẳng, và rằng việc đổi đơn vị không làm thay đổi $r$;
4. giải thích vì sao $r$ chỉ đo mức gần với một đường thẳng, và tìm ảnh hưởng của một điểm đơn lẻ nằm xa;
5. phân biệt tương quan của các trung bình nhóm với tương quan của từng người;
6. giải thích vì sao một tương quan trong một nghiên cứu quan sát không chứng minh được quan hệ nhân quả, và nêu tên các biến gây nhiễu có thể có.

## Bạn cần gì

Từ Chương 3, bạn cần số trung bình $\bar{x}$ và độ lệch chuẩn $\sigma$ của một dãy số liệu, với số chia $n$. Từ Chương 5, bạn cần điểm z (@def:zsc-score), trung bình và độ lệch chuẩn của nó (@prop:zsc-mean-sd), và ảnh hưởng của việc đổi đơn vị (@prop:zsc-change). Từ Chương 1, bạn cần [[observational-study|nghiên cứu quan sát]], [[confounding-variable|biến gây nhiễu]] và [[randomized-controlled-experiment|thí nghiệm có đối chứng ngẫu nhiên hóa]]. Từ S14, bạn cần [[scatter-plot|biểu đồ phân tán]] và [[trend-line|đường xu hướng]], và từ S20, các quy tắc về tổng (@prop:sig-constant, @prop:sig-factor, @prop:sig-add).
