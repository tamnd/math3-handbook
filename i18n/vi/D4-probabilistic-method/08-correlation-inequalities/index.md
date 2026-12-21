---
title: "Các bất đẳng thức tương quan: Harris, FKG và định lý bốn hàm"
source: content/D4-probabilistic-method/08-correlation-inequalities/index.md
source_hash: "db9a7a2f"
translator: agent
reviewed_by: ""
---

Hãy rút một đồ thị $G(6, 1/2)$. Nó chứa một tam giác với xác suất khoảng $0.823$. Giả sử bây giờ bạn biết rằng đồ thị liên thông. Tam giác trở nên dễ xuất hiện hơn, khó xuất hiện hơn, hay không đổi? Cả hai tính chất vẫn đúng khi ta thêm cạnh. Chương này chứng minh rằng những tính chất như vậy hỗ trợ lẫn nhau: khi biết đồ thị liên thông, tam giác xuất hiện với xác suất khoảng $0.866$. Với mọi $p$ thuộc $(0, 1)$, tính liên thông làm tam giác có khả năng xuất hiện ít nhất như trước, và điều này cũng đúng với mọi cặp tính chất loại này.

::: figure fig:corr-opening {fig=d4-corr-opening width=1}
Tám tập con của $\{1, 2, 3\}$, sắp theo quan hệ bao hàm; tập $\{1, 3\}$ được viết là $13$. (a) Tập trên $\mathcal{U}$ gồm các tập chứa $1$ hoặc chứa cả $2$ và $3$. (b) Tập dưới $\mathcal{D}$ gồm các tập có nhiều nhất một phần tử. Theo độ đo đều, $\mu(\mathcal{U}) = 5/8$ và $\mu(\mathcal{D}) = 1/2$, nhưng $\mu(\mathcal{U} \cap \mathcal{D}) = 1/8$, nhỏ hơn tích $5/16$.
:::

Bối cảnh là họ các tập con của một tập hữu hạn, sắp theo quan hệ bao hàm. Một biến cố đóng đối với việc lấy tập lớn hơn được gọi là một tập trên. Năm 1960, T. E. Harris chứng minh rằng hai tập trên tương quan dương theo một độ đo tích [@harris1960]. Năm 1978, R. Ahlswede và D. E. Daykin tìm ra một bất đẳng thức duy nhất đứng sau sự kiện này và các mở rộng của nó, đó là định lý bốn hàm [@ahlswede1978].

Chương này chứng minh các kết quả đó và dùng chúng cho đồ thị ngẫu nhiên, các họ giao nhau và mô hình thấm. Hai mục cuối chuyển sang tương quan âm: sự xảy ra rời nhau và cây khung ngẫu nhiên đều.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một họ tập hợp hay một tính chất của đồ thị có phải là tập trên hay tập dưới không;
- chứng minh bất đẳng thức Harris bằng quy nạp theo số điểm, và dùng nó cho giao của các biến cố tăng;
- chứng minh định lý bốn hàm và suy ra từ đó các bất đẳng thức Daykin, FKG và Holley;
- kiểm tra một độ đo có log-siêu môđula hay không, và tìm một độ đo không có tính chất này;
- chặn xác suất của sự xảy ra rời nhau của hai biến cố tăng bằng bất đẳng thức van den Berg-Kesten;
- tính chính xác các trung bình trên mọi tập con của một tập nhỏ, và kiểm tra từng bất đẳng thức bằng một chương trình.

## Kiến thức cần có

Từ F1, bạn cần [[partial-order|thứ tự bộ phận]] (@def:partial-order) và [[power-set|tập lũy thừa]] (@def:power-set). Từ N6, bạn cần [[product-measure|độ đo tích]] (@def:fub-product-measure). Từ P1, bạn cần [[covariance|hiệp phương sai]] (@def:covariance). Từ P3, bạn cần các đường băng qua một hình chữ nhật trong mô hình thấm (@ex:indep-percolation). Từ D1, bạn cần [[spanning-tree|cây khung]] (@def:spanning-tree), [[perfect-matching|cặp ghép hoàn hảo]] (@def:perfect-matching) và [[planar-graph|đồ thị phẳng]] (@def:plane-graph). Từ Chương 4, bạn cần [[binomial-random-graph|đồ thị ngẫu nhiên nhị thức]] và [[uniform-random-graph|đồ thị ngẫu nhiên đều]] (@def:gnp-model), [[monotone-graph-property|tính chất đồ thị đơn điệu]] (@def:gnp-monotone) và @prop:gnp-monotone-coupling. Từ Chương 5, bạn cần @thm:lll-general.
