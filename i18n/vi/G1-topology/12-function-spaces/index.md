---
title: Không gian hàm và tôpô compact-mở
source: content/G1-topology/12-function-spaces/index.md
source_hash: "69ec9c07"
translator: agent
reviewed_by: ""
---

Các ánh xạ liên tục từ một không gian vào một không gian khác lập thành một tập, và chương này biến tập đó thành một không gian. Có nhiều cách để nói hai ánh xạ gần nhau: tại hữu hạn điểm, đồng thời tại mọi điểm, hoặc trên mỗi tập compact. Cách cuối cho tôpô compact-mở. Các tập cơ sở của tôpô này đòi đồ thị của một ánh xạ đi qua các cửa sổ dựng trên các tập compact (@fig:fsp-opening). Với tôpô này, một đồng luân giữa hai ánh xạ trở thành một đường đi trong một không gian ánh xạ.

::: figure fig:fsp-opening {fig=g1-fsp-opening width=0.8}
Một tập mở tiền cơ sở $V(K, U)$ của tôpô compact-mở trên $C(\mathbb{R}, \mathbb{R})$. Cửa sổ là hình chữ nhật $K \times U$, với $K = [a, b]$ compact và $U$ là một khoảng mở. Ánh xạ $f$ thuộc $V(K, U)$, vì đồ thị của nó trên $K$ nằm trong cửa sổ. Ánh xạ $g$ ra khỏi cửa sổ, nên nó không thuộc $V(K, U)$.
:::

Mục 1 cho tập mọi ánh xạ tôpô tích, tức là tôpô hội tụ điểm. Mục 2 so sánh tôpô này với hội tụ đều và với hội tụ trên các tập compact. Mục 3 định nghĩa tôpô compact-mở, một tôpô không cần mêtric. Mục 4 chứng minh rằng phép lấy giá trị liên tục và rằng các ánh xạ hai biến là các ánh xạ vào một không gian ánh xạ; khi đó một đồng luân là một đường đi. Mục 5 chứng minh định lý Ascoli, định lý tìm các tập compact của ánh xạ. Mục 6 nhìn lại cả cuốn sách.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả các lân cận của một ánh xạ trong tôpô hội tụ điểm, tôpô hội tụ đều và tôpô hội tụ compact, và so sánh các tôpô này;
- định nghĩa tôpô compact-mở và chỉ ra rằng nó là tôpô hội tụ compact khi không gian đích là một không gian mêtric;
- chứng minh rằng phép lấy giá trị liên tục trên $C(X, Y) \times X$ khi $X$ là một không gian Hausdorff compact địa phương, và dùng luật mũ;
- xem một đồng luân như một đường đi trong một không gian ánh xạ;
- chứng minh định lý Ascoli và tìm các tập compact của $C(X, \mathbb{R}^n)$.

## Kiến thức cần có

Từ N3, bạn cần hội tụ đều, tính đồng liên tục và định lý Arzelà-Ascoli (@def:nsp-uniform-convergence, @thm:nsp-uniform-limit, @def:asc-equicontinuous-at, @def:asc-pointwise-bounded, @thm:asc-arzela-ascoli). Từ cuốn sách này, bạn cần tôpô tích, đường đi, tính compact, tính compact địa phương, lưới và định lý Tychonoff (@def:spq-product, @def:tcon-path-component, @thm:tcpt-tube, @def:tcpt-locally-compact, @lem:cplt-lch-closures, @def:fil-net-limit, @thm:tych-tychonoff).
