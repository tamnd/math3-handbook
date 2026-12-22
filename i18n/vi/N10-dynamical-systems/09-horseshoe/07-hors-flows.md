---
title: Móng ngựa trong các dòng
source: content/N10-dynamical-systems/09-horseshoe/07-hors-flows.md
source_hash: "41b9c738"
translator: agent
reviewed_by: ""
---

Móng ngựa là một ánh xạ, nhưng nguồn gốc của nó là một phương trình vi phân. Mục này đặt móng ngựa trở lại vào các dòng, bằng phép treo và bằng các ánh xạ Poincaré, và phát biểu hai định lý tìm thấy chúng gần các quỹ đạo đặc biệt của các dòng trong $\mathbb{R}^3$.

## Phép treo

Mục 1.7 đã dựng phép treo của một phép đồng phôi $f$ của $X$: dòng di chuyển các điểm của $X \times [0, 1]$ lên trên với tốc độ đơn vị và dán $(x, 1)$ với $(f(x), 0)$. Ánh xạ trở về của nó lên $X \times \{ 0 \}$ là $f$, với thời gian trở về $1$. Vậy một quỹ đạo đóng của phép treo có chu kỳ $n$ chính là một quỹ đạo của $f$ có chu kỳ nguyên tố $n$.

Với móng ngựa trên $\Lambda$, các điểm có chu kỳ nguyên tố $n$ được đếm từ $2^n$ điểm với $f^n(p) = p$ bằng cách bỏ đi các điểm có chu kỳ nhỏ hơn, như với ánh xạ nhân đôi ở Mục 1.3. Chia cho $n$ cho số các quỹ đạo đóng của phép treo:

| chu kỳ $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
|---|---|---|---|---|---|---|
| số điểm với $f^n(p) = p$ | $2$ | $4$ | $8$ | $16$ | $32$ | $64$ |
| số điểm có chu kỳ nguyên tố $n$ | $2$ | $2$ | $6$ | $12$ | $30$ | $54$ |
| số quỹ đạo đóng có chu kỳ $n$ | $2$ | $1$ | $2$ | $3$ | $6$ | $9$ |

Móng ngựa mở rộng thành một vi phôi của mặt phẳng giữ nguyên định hướng. Khi đó phép treo của nó là một dòng trên một khối xuyến đặc mở, nằm trong $\mathbb{R}^3$, nên móng ngựa sống trong một dòng ba chiều.

## Tại sao là ba chiều

Xét một dòng ôtônôm trong mặt phẳng có hữu hạn điểm cân bằng. Một quỹ đạo bị chặn của dòng đó có tập giới hạn là một điểm cân bằng, một quỹ đạo tuần hoàn, hoặc một hợp của các điểm cân bằng và các quỹ đạo nối chúng (@cor:pbt-general). Không dòng nào như vậy có một tập Cantor bất biến mà trên đó nó tác động như một phép dịch. Một ngoại lực tuần hoàn phá vỡ điều này. Phương trình $x'' = g(x, x', t)$ với $g$ tuần hoàn chu kỳ $T$ theo $t$ là một hệ ôtônôm ba biến $(x, x', t)$, với $t$ lấy theo môđun $T$. Ánh xạ Poincaré của nó tại các thời điểm $0, T, 2T, \ldots$ là một vi phôi của mặt phẳng, nơi Mục 9.6 đã tìm được các móng ngựa. Với phương trình Duffing chúng xuất hiện ngay khi ngoại lực thắng lực cản trong @eq:stm-duffing-threshold.

Một dòng ôtônôm trong $\mathbb{R}^3$ không cần ngoại lực. Một lát cắt hoành với dòng mang một ánh xạ Poincaré của một mặt, và một điểm đồng luân hoành của ánh xạ này cho một móng ngựa theo @thm:hors-smale-birkhoff. Hai kết quả tìm được các điểm như vậy gần các quỹ đạo trở về một điểm cân bằng.

## Định lý Shilnikov

::: proposition prop:hors-shilnikov (Định lý Shilnikov)
Cho $p$ là một điểm cân bằng của một dòng $C^2$ trong $\mathbb{R}^3$ có phần tuyến tính với các trị riêng $\lambda > 0$ và $-\rho \pm i \omega$ với $\omega \ne 0$ và
$$ 0 < \rho < \lambda , $$ {#eq:hors-shilnikov}
và giả sử một quỹ đạo $\Gamma$ tiến tới $p$ khi $t \to \infty$ và khi $t \to -\infty$. Khi đó mọi lân cận của $\Gamma \cup \{ p \}$ chứa vô hạn móng ngựa của các ánh xạ Poincaré trên các lát cắt ngang qua $\Gamma$, và do đó vô hạn quỹ đạo tuần hoàn.
:::

Kết quả này được phát biểu không có chứng minh; xem [@guckenheimer1983]. Hình ảnh đứng sau nó như sau. Một quỹ đạo rời đi gần $p$ dọc theo $\Gamma$ quay trở lại, xoắn ốc vào $p$ trong mặt phẳng của các trị riêng phức. Nó lại rời đi theo hướng của $\lambda$ sau một thời gian phụ thuộc vào việc nó đã đến gần $W^s(p)$ tới mức nào. Vì vậy một dải mỏng của một lát cắt ngang qua đường xoắn ốc đi vào trở về thành một đường xoắn ốc quấn quanh nhiều vòng. Điều kiện @eq:hors-shilnikov nói rằng sự giãn theo $\lambda$ thắng sự co theo $\rho$, nên mỗi vòng của đường xoắn ốc lại cắt dải như một móng ngựa.

## Hệ Lorenz

Với hệ Lorenz @eq:dep-lorenz với $\sigma = 10$ và $\beta = \frac83$, gốc tọa độ là một điểm yên ngựa có đa tạp ổn định hai chiều khi $\rho > 1$. Hai nhánh của đa tạp không ổn định của nó đi vòng quanh hai điểm cân bằng còn lại. Tại $\rho \approx 13.926$ cả hai nhánh trở về gốc tọa độ, thành một cặp quỹ đạo đồng luân. Với $\rho$ lớn hơn một chút, các quỹ đạo vốn là đồng luân bị phá vỡ, và dòng có một tập bất biến gần chúng mà trên đó một ánh xạ Poincaré liên hợp với một phép dịch [@guckenheimer1983]. Tập này không hút: các quỹ đạo bắt đầu gần nó lang thang một cách bất thường trong một thời gian rồi dừng lại ở một trong hai điểm cân bằng còn lại.

Khi $\rho$ tăng, tập này thay đổi, và gần $\rho \approx 24.06$ nó trở thành một tập hút, tập hút Lorenz của @sec:dep-sensitive trong N4 [@guckenheimer1983]. Chương 10 mô tả tập hút Lorenz qua ánh xạ các cực đại liên tiếp của nó, và phát biểu chứng minh có trợ giúp của máy tính rằng tập hút tồn tại với $\rho = 28$.

::: check chk:hors-flows
1. Tìm số các điểm có chu kỳ nguyên tố $7$ và $8$ của móng ngựa, và số các quỹ đạo đóng của phép treo có các chu kỳ này.
2. Các quỹ đạo tuần hoàn nào của móng ngựa cho hai quỹ đạo đóng có chu kỳ $3$ của phép treo? Cho mã của chúng.
3. Một điểm cân bằng trong $\mathbb{R}^3$ có các trị riêng $1$ và $-2 \pm i$. @prop:hors-shilnikov có áp dụng cho một quỹ đạo đồng luân của nó không? Còn với các trị riêng $2$ và $-1 \pm i$ thì sao?
:::
