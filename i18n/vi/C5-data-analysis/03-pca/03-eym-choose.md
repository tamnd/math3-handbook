---
title: Bao nhiêu thành phần
source: content/C5-data-analysis/03-pca/03-eym-choose.md
source_hash: "4faa894d"
translator: agent
reviewed_by: ""
---

Các thành phần chính thay $p$ biến bằng $k$ điểm. Việc chọn $k$ là một sự đánh đổi: $k$ nhỏ cho một bức tranh đơn giản, còn $k$ lớn giữ lại nhiều dữ liệu hơn. Không có định lý nào ấn định $k$, nhưng có bốn quy tắc thường dùng. Mỗi quy tắc nhìn vào các trị riêng $\lambda_1 \ge \dots \ge \lambda_p$ của $S$ theo cách riêng của nó.

## Tỉ lệ phương sai và biểu đồ scree

Quy tắc thứ nhất giữ $k$ nhỏ nhất mà các thành phần của nó mang một tỉ lệ cho trước của tổng phương sai, thường là 80, 90 hay 95 phần trăm. Theo @def:explained-variance, tỉ lệ này là $(\lambda_1 + \dots + \lambda_k) / \operatorname{tr} S$. Các chữ số cần 13 thành phần cho 80 phần trăm, 21 cho 90 phần trăm và 29 cho 95 phần trăm. Tại $k = 13$ tỉ lệ là 80.29 phần trăm. Phép kiểm thử `TestDigitCounts` kiểm tra ba con số này bằng hàm `CountFor`.

::: definition def:eym-scree (Biểu đồ scree)
**Biểu đồ scree** của một ma trận dữ liệu là đồ thị của các phương sai $\lambda_j$ của các thành phần chính của nó theo $j = 1, 2, \dots$.
:::

::: lean def:eym-scree
:::

R. Cattell đặt tên cho biểu đồ theo chữ scree, lớp đá vụn rời nằm dưới chân vách đá [@cattell1966]. Các trị riêng lớn tạo thành vách đá, còn các trị riêng nhỏ nằm trên một sườn dốc thoải đầy đá vụn. Quy tắc của ông giữ các thành phần đứng trước chỗ sườn dốc bắt đầu, tại chỗ uốn hay khuỷu của biểu đồ. Khuỷu dễ thấy trong một ví dụ sạch và khó thấy trong dữ liệu thực. Các chữ số trong @fig:eym-scree giảm nhanh qua sáu thành phần đầu tiên rồi giảm chậm, không có chỗ uốn rõ.

::: figure fig:eym-scree {fig=c5-eym-scree width=0.9}
Biểu đồ scree của các chữ số: các phương sai $\lambda_1, \dots, \lambda_{30}$ của các thành phần (các chấm màu nhấn), với đường Kaiser ở trung bình của chúng 18.78 (đường xám) và đường cong của phân tích song song (nét đứt xám). Đường cong cho các trị riêng trung bình của ma trận hiệp phương sai mẫu của 50 ma trận mô phỏng cỡ $1797 \times 64$, với các cột chuẩn độc lập có cùng phương sai như các điểm ảnh (hạt giống 20260301). Quy tắc Kaiser giữ 14 thành phần và phân tích song song giữ 9, với $\lambda_9 = 40.31$ nằm trên đường cong (38.31) và $\lambda_{10} = 37.01$ nằm dưới nó (37.35).
:::

## Quy tắc Kaiser

H. Kaiser đề xuất giữ các thành phần có phương sai lớn hơn phương sai trung bình $\operatorname{tr} S / p$ [@kaiser1960]. Một thành phần như vậy mang nhiều phương sai hơn một biến trung bình. Ông phát biểu quy tắc cho dữ liệu chuẩn hóa, ở đó $S$ là ma trận tương quan và trung bình bằng 1. Vậy với dữ liệu chuẩn hóa, quy tắc giữ các thành phần có $\lambda_j > 1$. Với các chữ số, trung bình là 18.78, và 14 trị riêng nằm trên nó.

Quy tắc này đơn giản và thường giữ quá nhiều thành phần khi $p$ lớn. Ngay cả dữ liệu hoàn toàn không có cấu trúc cũng có các trị riêng mẫu nằm trên trung bình. Quy tắc tiếp theo đo xem chúng nằm trên bao xa.

## Phân tích song song

Cho các cột của $X$ là các biến chuẩn độc lập. Ma trận hiệp phương sai thật là ma trận chéo, và mọi hướng chỉ mang phương sai của các biến. Ma trận hiệp phương sai mẫu vẫn có các trị riêng không bằng nhau, vì việc lấy mẫu làm chúng tản ra. Trị riêng lớn nhất của một mẫu như vậy nằm cao hơn hẳn phương sai lớn nhất của một cột, càng cao khi $p / n$ càng lớn.

J. Horn đề xuất so sánh dữ liệu với độ tản này [@horn1965]. **Phân tích song song** mô phỏng nhiều ma trận dữ liệu cùng cỡ với $X$ có các cột chuẩn độc lập, và tính trung bình $\mu_j$ của trị riêng thứ $j$ của ma trận hiệp phương sai mẫu của chúng. Nó giữ các thành phần đứng trước $j$ đầu tiên có $\lambda_j \le \mu_j$. Horn làm việc với ma trận tương quan. Ta dùng ma trận hiệp phương sai và cho mỗi cột mô phỏng phương sai của cột tương ứng của $X$.

::: algorithm alg:eym-parallel (Phân tích song song)
1. $s_l \leftarrow$ độ lệch chuẩn của cột $l$ của $X$, với $l = 1, \dots, p$
2. $\mu_j \leftarrow 0$ với $j = 1, \dots, \min(n, p)$
3. lặp lại $R$ lần:
4. | $Y \leftarrow$ ma trận $n \times p$ với $y_{il} = s_l g_{il}$, mỗi $g_{il}$ chuẩn tắc
5. | $t_1 \ge t_2 \ge \dots \leftarrow$ các giá trị kỳ dị của $Y_c$ đã quy tâm
6. | $\mu_j \leftarrow \mu_j + t_j^2 / \bigl( (n - 1) R \bigr)$ với mỗi $j$
7. $k \leftarrow$ $j$ lớn nhất có $\lambda_i > \mu_i$ với mọi $i \le j$, hoặc 0 nếu $\lambda_1 \le \mu_1$
8. trả về $\mu$ và $k$
:::

Hàm `Parallel` của gói `pca` thực hiện các dòng 1 đến 6 với một hạt giống cố định, và `Retained` thực hiện dòng 7. Mỗi lần lặp tốn một SVD rút gọn, $O(np \min(n, p))$ phép toán. Dòng 5 dùng SVD vì các lý do của @sec:eym-svd.

```go file=examples/C5/pca/pca.go region=eym-parallel
for r := 0; r < reps; r++ {
    Y := mat.New(n, p)
    for i := 0; i < n; i++ {
        for j := 0; j < p; j++ {
            Y.Set(i, j, sd[j]*rng.NormFloat64())
        }
    }
    Yc, _ := Centre(Y)
    s, err := svd.Values(Yc)
    if err != nil {
        return nil, err
    }
    for j := range mean {
        mean[j] += s[j] * s[j] / float64(n-1) / float64(reps)
    }
}
```

Với các chữ số, phân tích song song giữ 9 thành phần. Trong @fig:eym-scree, trị riêng thứ chín 40.31 nằm trên giá trị 38.31 của đường cong, và trị riêng thứ mười 37.01 nằm dưới 37.35. Phép kiểm thử `TestParallelDigits` tìm được cùng con số đó với một hạt giống khác. Đường cong mô phỏng bắt đầu gần 47 và giảm chậm, cao hơn nhiều so với phương sai trung bình 18.78 của một điểm ảnh. Vậy đường Kaiser nằm dưới phần lớn nhiễu, và quy tắc của ông giữ cả những thành phần mà dữ liệu ngẫu nhiên cũng sinh ra.

## Hai tập dữ liệu

Các con chim cánh cụt của Chương 1 của tập này có bốn số đo cơ thể với các đơn vị khác nhau, nên trước hết ta chuẩn hóa chúng [@gorman2014]. Với 342 con chim có đủ cả bốn số đo, ma trận tương quan có các trị riêng 2.754, 0.773, 0.365 và 0.108. Tổng của chúng là 4, số biến. Các tỉ lệ là 68.84, 19.31, 9.13 và 2.71 phần trăm. Vậy hai thành phần mang 88.16 phần trăm phương sai và ba thành phần mang 97.29 phần trăm.

Quy tắc Kaiser giữ một thành phần cho chim cánh cụt, vì chỉ có $2.754$ lớn hơn 1. Phân tích song song cũng giữ một, và `TestPenguinShares` kiểm tra các tỉ lệ cùng con số này. Tuy vậy, một bức tranh trên mặt phẳng vẫn cần hai thành phần, và thành phần thứ hai tách ra một loài, như @sec:eym-beyond cho thấy. Với các chữ số, các quy tắc cho 9, 13, 14 và 21 thành phần. Mục đích quyết định chọn giữa chúng: hai cho một bức tranh, một tỉ lệ phương sai cho việc nén, và phân tích song song để tách cấu trúc khỏi nhiễu.

## Một bài toán không lồi lành tính

Cực đại trong @eq:eym-trace-max chạy trên các ma trận $W$ có các cột trực chuẩn. Tập này không lồi, và bài toán cũng vậy, nên các phương pháp tối ưu lồi không áp dụng được. Thế nhưng bài toán lại dễ. Cho $\lambda_k > \lambda_{k+1}$. Các điểm tới hạn của $\operatorname{tr}(W^{\mathsf T} S W)$ trên tập này là các $W$ có các cột sinh ra cùng không gian con với $k$ vectơ riêng trực chuẩn nào đó của $S$. Chỉ bao tuyến tính của $V_k$ cho một cực đại địa phương. Tại mọi điểm tới hạn khác, hàm vẫn tăng theo một hướng nào đó. Vậy một phương pháp leo theo hàm và không dừng ở những điểm như vậy sẽ tìm được không gian con chính. Chương 12 của C4 Tối ưu hóa nghiên cứu các bài toán không lồi lành tính như vậy.

::: check chk:eym-choose
1. Vì sao các trị riêng của một ma trận tương quan của $p$ biến luôn có tổng bằng $p$?
2. Các hoa diên vĩ có các trị riêng hiệp phương sai 4.2282, 0.2427, 0.0782 và 0.0238. Quy tắc Kaiser giữ bao nhiêu thành phần?
3. Trong phân tích song song, vì sao trung bình của trị riêng mô phỏng lớn nhất lại lớn hơn phương sai lớn nhất của một cột?
:::
