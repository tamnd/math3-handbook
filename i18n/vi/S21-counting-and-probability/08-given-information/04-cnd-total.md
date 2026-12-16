---
title: "Công thức xác suất toàn phần"
source: content/S21-counting-and-probability/08-given-information/04-cnd-total.md
source_hash: "e352a642"
translator: agent
reviewed_by: ""
---

Một nhà máy có ba máy làm bu lông. Máy 1 làm một nửa số bu lông, máy 2 làm 30% và máy 3 làm 20%. Trong số bu lông của máy 1, 2% bị lỗi. Với máy 2, tỉ lệ là 3%, và với máy 3, tỉ lệ là 5%. Lấy ngẫu nhiên một bu lông từ sản lượng của ngày. Xác suất để nó bị lỗi là bao nhiêu? Ta biết đáp số cho mỗi máy. Mục này ghép ba đáp số đó lại với nhau.

## Chia không gian mẫu

::: definition def:cnd-partition (Phân hoạch) {lean="none: the school name for a finite family of pairwise disjoint events whose union is the whole sample space"}
Các biến cố $B_1, B_2, \dots, B_k$ là một phân hoạch của không gian mẫu khi chúng đôi một xung khắc và hợp của chúng là $\Omega$. Khi đó mỗi kết quả nằm trong đúng một biến cố trong số đó.
:::

Ba máy cho một phân hoạch: mỗi bu lông đến từ đúng một máy. Một biến cố $B$ và phần bù $B^{c}$ của nó luôn cho một phân hoạch với $k = 2$.

::: theorem thm:cnd-total (Công thức xác suất toàn phần)
Cho $B_1, \dots, B_k$ là một phân hoạch của $\Omega$, với $P(B_i) > 0$ với mỗi $i$. Khi đó với mỗi biến cố $A$,
$$ P(A) = P(B_1) \cdot P(A \mid B_1) + P(B_2) \cdot P(A \mid B_2) + \dots + P(B_k) \cdot P(A \mid B_k). $$
:::

::: proof
Mỗi kết quả của $A$ nằm trong đúng một $B_i$. Vì vậy $A$ là hợp của các biến cố $A \cap B_1, \dots, A \cap B_k$, và các biến cố này là xung khắc, vì các $B_i$ là xung khắc. Theo công thức cộng,
$$ P(A) = P(A \cap B_1) + \dots + P(A \cap B_k). $$
Theo công thức nhân, $P(A \cap B_i) = P(B_i) \cdot P(A \mid B_i)$ với mỗi $i$.
:::

Đây là **công thức xác suất toàn phần**. Nói bằng lời: xác suất của $A$ là một trung bình có trọng số của các xác suất có điều kiện của nó, và các trọng số là xác suất của các phần. Khi các phần chỉ là $B$ và $B^{c}$, công thức có dạng
$$ P(A) = P(B) \cdot P(A \mid B) + P(B^{c}) \cdot P(A \mid B^{c}). $$

## Cây của công thức

Trong một sơ đồ cây, các phần $B_1, \dots, B_k$ là các nhánh của giai đoạn thứ nhất, và $A$ là một kết quả của giai đoạn thứ hai. Mỗi tích $P(B_i) \cdot P(A \mid B_i)$ là một đường đi kết thúc ở $A$. Công thức cộng các đường đi này.

::: example ex:cnd-bolts (Bu lông bị lỗi)
Với các bu lông của phần mở đầu, @fig:cnd-total cho thấy cây. Các đường đi kết thúc ở “bị lỗi” cho
$$ P(\text{bị lỗi}) = 0.5 \cdot 0.02 + 0.3 \cdot 0.03 + 0.2 \cdot 0.05 = 0.010 + 0.009 + 0.010 = 0.029. $$
Vì vậy 2.9% tất cả các bu lông bị lỗi.
:::

::: figure fig:cnd-total {fig=s21-cnd-total width=0.8}
Cây của các bu lông. Giai đoạn thứ nhất là máy, với các xác suất 0.5, 0.3 và 0.2. Giai đoạn thứ hai là “bị lỗi” hoặc “tốt”, với các xác suất có điều kiện của mỗi máy. Ba đường đi kết thúc ở “bị lỗi” có các xác suất 0.010, 0.009 và 0.010, và tổng của chúng là 0.029.
:::

Một phép đếm bu lông cho cùng một số, và đó là một cách kiểm tra tốt. Hãy nghĩ đến 1000 bu lông. Máy 1 làm 500, và 2% trong số đó, 10 bu lông, bị lỗi. Máy 2 làm 300, với 9 bu lông bị lỗi. Máy 3 làm 200, với 10 bu lông bị lỗi. Vì vậy 29 trong 1000 bu lông bị lỗi.

::: example ex:cnd-two-bags (Một túi được chọn bằng xúc xắc)
Túi 1 có 3 viên bi đỏ và 1 viên bi xanh. Túi 2 có 1 viên bi đỏ và 2 viên bi xanh. Gieo một con xúc xắc. Nếu ra 1 hoặc 2, lấy một viên bi từ túi 1, còn không thì từ túi 2. Tìm xác suất lấy được một viên bi đỏ.

Phân hoạch là “túi 1” và “túi 2”, với các xác suất $\frac{1}{3}$ và $\frac{2}{3}$. Vì vậy
$$ P(\text{đỏ}) = \frac{1}{3} \cdot \frac{3}{4} + \frac{2}{3} \cdot \frac{1}{3} = \frac{1}{4} + \frac{2}{9} = \frac{17}{36} \approx 0.47. $$
Các viên bi không đồng khả năng. Một viên bi đỏ của túi 2 được lấy thường xuyên hơn một viên bi đỏ của túi 1, nên ta không thể đếm 7 viên bi.
:::

::: example ex:cnd-second-heart (Lá bài thứ hai)
Rút hai lá bài không hoàn lại. Tìm xác suất để lá thứ hai là lá cơ.

Chia theo lá thứ nhất: một lá cơ, hoặc không phải lá cơ. Khi biết lá thứ nhất là lá cơ, 12 trong 51 lá còn lại là lá cơ. Khi biết đó là một lá khác, 13 trong 51 lá là lá cơ. Vì vậy
$$ P(\text{lá thứ hai là lá cơ}) = \frac{13}{52} \cdot \frac{12}{51} + \frac{39}{52} \cdot \frac{13}{51} = \frac{156 + 507}{2652} = \frac{663}{2652} = \frac{1}{4}. $$
Số này bằng số của lá thứ nhất, như @ex:eql-second-card đã tìm ra nhờ tính đối xứng.
:::

::: pitfall pit:cnd-plain-mean (Một trung bình không có trọng số)
Tỉ lệ lỗi của ba máy là 2%, 3% và 5%. Trung bình cộng đơn giản của chúng là $\frac{2 + 3 + 5}{3} \approx 3.3\%$, nhưng đáp số đúng là 2.9%. Trung bình đơn giản coi ba máy như thể chúng làm cùng một số bu lông. Công thức xác suất toàn phần gán trọng số cho mỗi tỉ lệ bằng xác suất của phần của nó. Trung bình đơn giản chỉ đúng khi các phần là đồng khả năng.
:::

::: check chk:cnd-total
1. 60% số ngày học trời khô ráo. Xe buýt đến muộn vào 10% số ngày khô ráo và 30% số ngày mưa. Tìm xác suất để xe buýt đến muộn vào một ngày cho trước.
2. Tung một đồng xu. Nếu ra mặt ngửa, gieo một con xúc xắc, và nếu ra mặt sấp, gieo hai con xúc xắc. Tìm xác suất có ít nhất một mặt 6.
3. Trong @ex:cnd-two-bags, thay đổi quy tắc: lấy từ túi 1 khi ra số chẵn. Tìm xác suất lấy được viên đỏ.
4. Trong một lớp, 40% học sinh ở trong câu lạc bộ cờ vua. Trong số thành viên câu lạc bộ, 75% thích giải đố, và trong số những học sinh khác, 50%. Tỉ lệ nào của lớp thích giải đố?
:::
