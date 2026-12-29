---
title: "Tóm tắt"
source: content/G24-olympiad-geometry/07-lengths-sines/summary.md
source_hash: "80fef064"
translator: agent
reviewed_by: ""
---

1. Khi một đường thẳng đi qua $A$ cắt đường thẳng $BC$, bổ đề tỉ số tính tỉ số chia $BC$ theo hai cạnh và hai sin. Từ đó suy ra định lý Ceva dạng sin, và @lem:lgt-one-angle cho biết nghiệm tìm được là duy nhất.
2. Với $P$ không nằm trên đường thẳng chứa cạnh nào, lấy đối xứng $AP$, $BP$, $CP$ qua các đường phân giác. Các đường thẳng mới cắt nhau tại điểm liên hợp đẳng giác $P^*$, hoặc song song với nhau khi $P$ nằm trên $\Gamma$.
3. Trong một tam giác không có góc vuông, trực tâm và tâm đường tròn ngoại tiếp là hai điểm liên hợp đẳng giác của nhau. Tâm đường tròn nội tiếp là điểm liên hợp đẳng giác của chính nó. Đường đối trung chia $BC$ theo tỉ số $c^2 : b^2$ và đi qua giao điểm của hai tiếp tuyến tại $B$ và $C$.
4. Định lý Stewart cho độ dài của mọi đường cevian theo hai phần của cạnh, kể cả khi chân nằm ngoài cạnh.
5. Bất đẳng thức Ptolemy đúng với bốn điểm khác nhau bất kỳ. Dấu bằng xảy ra khi và chỉ khi bốn điểm nằm trên một đường tròn hoặc một đường thẳng, đồng thời $A$ và $C$ tách $B$ và $D$.

## Các định lý của chương

| Kết quả | Nội dung | Nhãn |
| --- | --- | --- |
| bổ đề tỉ số | $\lvert BD \rvert / \lvert DC \rvert = (c \sin \angle BAD)/(b \sin \angle DAC)$ với $D$ trên đường thẳng $BC$ | @lem:lgt-ratio |
| định lý Ceva dạng sin | khi các chân nằm bên trong các cạnh, ba đường cevian cắt nhau tại một điểm khi và chỉ khi tích của ba tỉ số sin bằng $1$ | @thm:lgt-sine-ceva |
| phương trình với một góc chưa biết | với $0^\circ < \varphi < 180^\circ$, $\sin x / \sin(\varphi - x)$ đồng biến trên khoảng $0^\circ < x < \varphi$ | @lem:lgt-one-angle |
| điểm liên hợp đẳng giác | ba đường đẳng giác cắt nhau tại $P^*$ khi $P$ không nằm trên $\Gamma$, và song song khi $P$ nằm trên $\Gamma$ | @thm:lgt-isogonal |
| tỉ số của đường đối trung | $\lvert BS \rvert / \lvert SC \rvert = c^2/b^2$ | @prop:lgt-symmedian-ratio |
| đường đối trung và hai tiếp tuyến | hai tiếp tuyến tại $B$ và $C$ cắt nhau trên đường đối trung khi $A \ne 90^\circ$ | @prop:lgt-symmedian-tangents |
| định lý Stewart | $b^2 m + c^2 n = a(d^2 + mn)$ | @thm:lgt-stewart |
| độ dài đường phân giác | $\lvert AD \rvert^2 = bc\bigl(1 - a^2/(b + c)^2\bigr)$ | @cor:lgt-bisector |
| định lý Ptolemy | $\lvert AB \rvert \lvert CD \rvert + \lvert BC \rvert \lvert DA \rvert \ge \lvert AC \rvert \lvert BD \rvert$ | @thm:lgt-ptolemy |
| tam giác đều | $\lvert PA \rvert \le \lvert PB \rvert + \lvert PC \rvert$, dấu bằng xảy ra trên cung $BC$ không chứa $A$ của đường tròn ngoại tiếp | @cor:lgt-equilateral |

## Các ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P^*$ | điểm liên hợp đẳng giác của điểm $P$, tức là giao điểm của các đường đẳng giác của $AP$, $BP$, $CP$ | @sec:lgt-isogonal |
| $\mathbf{e}(\theta)$ | vectơ đơn vị $(\cos\theta, \sin\theta)$ ứng với góc $\theta$ | @sec:lgt-isogonal |
