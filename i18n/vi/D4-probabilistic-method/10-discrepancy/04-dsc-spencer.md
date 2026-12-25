---
title: "Sáu độ lệch chuẩn"
source: content/D4-probabilistic-method/10-discrepancy/04-dsc-spencer.md
source_hash: "38c50133"
translator: agent
reviewed_by: ""
---

@thm:dsc-partial-coloring tô màu một phần mười số điểm và giữ mọi tổng ở cỡ $\sqrt{n}$ khi $m = n$. Ta áp dụng nó một lần nữa cho các điểm còn lại, rồi lại một lần nữa. Các vòng co lại nhanh, nên các cận của các vòng có tổng hữu hạn cỡ $\sqrt{n}$.

::: theorem thm:dsc-spencer (Spencer) {lean="none: rests on thm:dsc-partial-coloring"}
Cho $m \ge n \ge 1$, và cho $\mathcal{S}$ là một hệ gồm $m$ tập trên $[n]$. Khi đó
$$ \operatorname{disc}(\mathcal{S}) < 120 \sqrt{n} + 78 \sqrt{n \ln(m/n)} . $$ {#eq:dsc-spencer-bound}
Nói riêng, $n$ tập trên $n$ điểm có độ lệch nhỏ hơn $120 \sqrt{n}$.
:::

::: proof
Ta tô màu các điểm theo các vòng $j = 0, 1, 2, \dots$. Đặt $P_0 = [n]$, và gọi $P_j$ là tập các điểm chưa có màu trước vòng $j$, với $n_j = \lvert P_j \rvert$. Nếu $n_j = 0$, ta dừng. Nếu không, các tập $S_i \cap P_j$ tạo thành một hệ gồm $m$ tập trên $n_j$ điểm, và $m \ge n \ge n_j$. Theo @thm:dsc-partial-coloring, $P_j$ có một phép tô màu một phần $y_j$ với ít nhất $n_j/10$ điểm được tô màu và
$$ \lvert y_j(S_i \cap P_j) \rvert < 4 \sqrt{n_j \ln(2m/n_j)} \quad \text{với mỗi } i . $$
Ta cho các điểm được $y_j$ tô màu nhận hẳn màu của chúng, và $P_{j+1}$ là tập các điểm với $y_j = 0$. Khi đó $n_{j+1} \le 0.9 \, n_j$, và $n_{j+1} < n_j$ vì $y_j$ tô màu ít nhất một điểm. Vậy các vòng sẽ dừng, và $n_j \le 0.9^j n$ với mỗi vòng. Phép tô màu cuối cùng $\chi$ trùng với $y_j$ trên các điểm được $y_j$ tô màu, nên
$$ \lvert \chi(S_i) \rvert = \Bigl\lvert \sum_j y_j(S_i \cap P_j) \Bigr\rvert < \sum_j 4 \sqrt{n_j \ln(2m/n_j)} . $$ {#eq:dsc-rounds}

Ta chặn từng số hạng. Viết $n_j \ln(2m/n_j) = n \, \varphi(t_j) + n_j \ln(m/n)$, với $t_j = n_j/n$ và $\varphi(t) = t \ln(2/t)$. Đạo hàm $\varphi'(t) = \ln(2/t) - 1$ dương với $t < 2/e$. Vậy $\varphi$ tăng trên $(0, 2/e]$, và giá trị lớn nhất của nó trên $(0, 1]$ là $\varphi(2/e) = 2/e$. Đặt $g_j = 2/e$ với $j \le 2$ và $g_j = 0.9^j \ln(2/0.9^j)$ với $j \ge 3$. Với $j \ge 3$ ta có $t_j \le 0.9^j \le 0.729 < 2/e$, nên $\varphi(t_j) \le g_j$ với mọi $j$. Với $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$ và $n_j \le 0.9^j n$,
$$ 4 \sqrt{n_j \ln(2m/n_j)} \le 4 \sqrt{g_j} \, \sqrt{n} + 4 \cdot 0.9^{j/2} \sqrt{n \ln(m/n)} . $$
Chuỗi $\sum_j \sqrt{g_j}$ hội tụ, vì $g_j \le (1 + j) \, 0.9^j$ với $j \ge 3$, và tính tổng bằng máy cho $29.8856$ chính xác đến bốn chữ số thập phân. Vậy các phần thứ nhất của @eq:dsc-rounds có tổng nhỏ hơn $4 \cdot 29.886 \sqrt{n} < 120 \sqrt{n}$. Các phần thứ hai có tổng không quá $4 \sqrt{n \ln(m/n)} / (1 - \sqrt{0.9}) < 78 \sqrt{n \ln(m/n)}$. Với $m = n$, phần thứ hai bằng 0.
:::

@fig:dsc-iterate cho thấy các số hạng $4 \sqrt{g_j}$ với $m = n$ và tổng tích lũy của chúng. Tổng này tăng chậm, vì các vòng chỉ co lại theo hệ số $0.9$.

::: figure fig:dsc-iterate {fig=d4-dsc-iterate width=1}
Các cận của các vòng trong chứng minh của @thm:dsc-spencer với $m = n$, tính theo đơn vị $\sqrt{n}$. Vòng $j$ để lại không quá $0.9^j n$ điểm chưa có màu và góp ít hơn $4 \sqrt{g_j}$ vào mỗi tổng. (a) Các số hạng $4 \sqrt{g_j}$ với $j = 0, \dots, 60$, bắt đầu từ $3.43$. (b) Tổng tích lũy của chúng, đạt $110.15$ tại $j = 60$. Đường đứt nét là tổng đầy đủ $119.54$.
:::

Một phép tô màu một phần tô màu được một phần năm số điểm, với $\lambda$ được chọn lại trong mỗi vòng, cho một hằng số dưới 40 (@exr:dsc-six).

::: remark rem:dsc-six (Hằng số của Spencer)
Năm 1985, Spencer chứng minh rằng $n$ tập trên $n$ điểm có độ lệch không quá $6 \sqrt{n}$ [@spencer1985]. Chứng minh của ông theo cùng một kế hoạch gồm các vòng, với các ước lượng tinh hơn cho số phép tô màu trong một hộp. Với $m \ge n$ tập, ông chứng minh một cận cỡ $\sqrt{n \ln(2m/n)}$. Dưới một phép tô màu ngẫu nhiên, tổng trên một tập gồm $n$ điểm có độ lệch chuẩn $\sqrt{n}$. Vậy $6 \sqrt{n}$ là sáu độ lệch chuẩn, và tên của định lý bắt nguồn từ đó.
:::

Cỡ $\sqrt{n}$ là tốt nhất có thể. Theo @thm:dsc-hadamard-lower, các tập Hadamard cấp $n$ có độ lệch ít nhất $\sqrt{n}/2$, và theo @prop:dsc-random-lower, phần lớn các hệ ngẫu nhiên cũng vậy, với $\sqrt{n}/8$. Vậy hằng số tốt nhất $K$ sao cho mọi hệ gồm $n$ tập trên $n$ điểm, với mọi $n$, có $\operatorname{disc} \le K \sqrt{n}$ nằm giữa 1 và 6, vì một tập gồm một điểm đã đòi hỏi $K \ge 1$.

::: pitfall pit:dsc-constants (Các hằng số lớn)
Cận của @thm:dsc-random là $\sqrt{2 n \ln(2n)}$, và cận của @thm:dsc-spencer là $120 \sqrt{n}$. Với $n = 10^6$, chúng vào khoảng $5\,387$ và $120\,000$. Cận $120 \sqrt{n}$ chỉ nhỏ hơn khi $2 \ln(2n) > 14\,400$, và ngay cả $6 \sqrt{n}$ cũng chỉ nhỏ hơn với $n > e^{18}/2 > 3 \cdot 10^7$. Định lý này là một khẳng định về cỡ tăng trưởng.
:::

::: check chk:dsc-spencer
1. Vì sao mỗi vòng của chứng minh có ít nhất cũng nhiều tập như số điểm, để @thm:dsc-partial-coloring áp dụng được?
2. Với $n = 1000$ điểm, còn lại nhiều nhất bao nhiêu điểm chưa có màu sau 10 vòng? Sau bao nhiêu vòng thì chứng minh chắc chắn dừng?
3. Với $m = 100 n$, hãy tính cận @eq:dsc-spencer-bound theo đơn vị $\sqrt{n}$, và so sánh nó với cận $\sqrt{2 \ln(2m)}$ của @thm:dsc-random theo cùng đơn vị với $n = 10^6$.
:::
