---
title: "Sóng con và giải tích đa phân giải"
source: content/C6-signal-processing/07-wavelets/index.md
source_hash: "e159b270"
translator: agent
reviewed_by: ""
---

Một bản ghi có $1024$ mẫu. $341$ mẫu đầu bằng $0$ và các mẫu còn lại bằng $1$. Một con số mô tả được nó: vị trí của bước nhảy. Nhưng cả $1024$ giá trị của biến đổi Fourier rời rạc của nó đều khác $0$, và $11$ giá trị lớn nhất bỏ sót $14$ phần trăm bản ghi tính theo chuẩn. Cơ sở nào mô tả được một tín hiệu có bước nhảy bằng ít con số?

Ý tưởng là nhìn tín hiệu ở nhiều tỉ lệ. Ta thay mỗi cặp mẫu cạnh nhau bằng trung bình của chúng và ghi lại hiệu. Rồi ta làm như vậy với các trung bình, và cứ thế tiếp tục (@fig:wvlt-haar). Ở nơi tín hiệu là hằng, các hiệu bằng $0$. Bản ghi có một bước nhảy cho $10$ hiệu khác không và một trung bình, nên $11$ con số cho lại nó một cách chính xác.

::: figure fig:wvlt-haar {fig=c6-wvlt-haar width=0.95}
Tín hiệu khối $(3, 5, 4, 8, 13, 11, 7, 5)$ (trên cùng bên trái) và các trung bình của nó trên $2$, $4$ và $8$ mẫu (bên trái, từ trên xuống). Bên phải: một nửa hiệu của hai số cạnh nhau mà mỗi trung bình thay thế. Các trung bình của một hàng và các hiệu ở bên cạnh cho lại hàng phía trên.
:::

Trung bình và hiệu tạo ra các bậc thang, và bậc thang là một công cụ thô đối với một tín hiệu trơn. Chương này thay chúng bằng những hàm tốt hơn. Một bộ lọc có vài hệ số thay cho trung bình, và một bộ lọc thứ hai thay cho hiệu. Ta tìm xem những bộ lọc nào cho một cơ sở trực chuẩn của $L^2(\mathbb{R})$, và dựng các bộ lọc nổi tiếng của Daubechies. Từ bốn hệ số trở lên, các hàm của chúng liên tục. Các hàm này bằng không ở ngoài một khoảng bị chặn, và các sóng con trực giao với mọi đa thức bậc thấp, cũng như sóng con Haar trực giao với các hằng số.

## Mục tiêu

Sau chương này, bạn có thể:

- tính biến đổi Haar của một bản ghi và đọc các bước nhảy của bản ghi từ đó;
- định nghĩa một giải tích đa phân giải và tìm bộ lọc của hàm tỉ lệ của nó;
- dựng một cơ sở sóng con trực chuẩn từ một bộ lọc, và chứng minh rằng đó là một cơ sở trực chuẩn;
- biến đổi một bản ghi trong thời gian tuyến tính, và lấy lại nó;
- quyết định khi nào một bộ lọc có hữu hạn hệ số cho một hàm tỉ lệ, và vẽ hàm đó;
- chặn các hệ số sóng con của một hàm trơn, và chứng minh định lý Daubechies về các bộ lọc ngắn nhất;
- biến đổi số nguyên thành số nguyên bằng sơ đồ nâng, và biến đổi một ảnh.

## Kiến thức cần có

Từ N8 bạn cần biến đổi Fourier cùng với các quy tắc của nó (@prop:ftr-rules, @prop:ftr-derivative), định lý Plancherel (@thm:plch-plancherel) và tính duy nhất của các hệ số Fourier (@thm:fser-uniqueness). Từ N7 bạn cần các hệ trực chuẩn đầy đủ (@thm:hilb-parseval) và hệ Haar trên $[0, 1]$ (@prop:hilb-haar-complete). Từ N6 bạn cần bổ đề Fatou và định lý hội tụ bị trội (@thm:mct-fatou, @thm:mct-dominated), và từ N3 là điều kiện Hölder (@def:mcont-holder). Từ cuốn sách này bạn cần biến đổi của một dãy (@def:ltis-frequency-response), phép đổi tốc độ lấy mẫu (@def:smpl-resampling), và định lý của Fejér và Riesz (@thm:ztrf-fejer-riesz).

Như trước, $\hat f(\xi) = \int f(x) \, e^{-2\pi i x \xi} \, dx$ với một hàm, $\hat h(\omega) = \sum_n h[n] \, e^{-in\omega}$ với một dãy, và $\langle f, g \rangle = \int \overline{f} g$. Với một hàm $f$ trên $\mathbb{R}$ và các số nguyên $j$, $k$, ta viết
$$ f_{j, k}(x) = 2^{j/2} f(2^j x - k) . $$ {#eq:wvlt-jk}
Thừa số $2^{j/2}$ giữ nguyên chuẩn. Số $j$ lớn ứng với một tỉ lệ mịn: nếu $f$ sống trên $[0, 1]$ thì $f_{j, k}$ sống trên $[k 2^{-j}, (k + 1) 2^{-j}]$.
