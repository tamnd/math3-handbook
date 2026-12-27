---
title: "Các câu đúng của số học"
source: content/F8-model-theory/08-omitting-types/01-omty-opening.md
source_hash: "a283221f"
translator: agent
reviewed_by: ""
---

Phần mở đầu đã xét các mô hình của mọi câu đúng về các số tự nhiên. Mục này mô tả hình ảnh ấy bằng các kiểu, tìm một kiểu mà mỗi mô hình đều thực hiện và một kiểu mà một mô hình nào đó bỏ qua, rồi nêu các câu hỏi của chương.

## Những gì mỗi mô hình đều chứa

Đặt $T = \operatorname{Th}(\mathfrak{N})$, tức là số học đúng, tập các $\mathcal{L}_A$-câu đúng trong mô hình chuẩn $\mathfrak{N}$ (@def:pa-standard-model). Vì $\mathfrak{N} \models \mathsf{PA}$, mỗi mô hình $\mathfrak{M}$ của $T$ là một mô hình của $\mathsf{PA}$. Theo @prop:pa-standard-initial, các giá trị $\bar{n}^{\mathfrak{M}}$ của các số hạng số đôi một khác nhau, và chúng tạo thành một đoạn đầu của $\mathfrak{M}$. Mỗi phần tử khác nằm trên tất cả các giá trị ấy.

Ta xét phần tử $5$. Công thức $x = \bar{5}$ có đúng một nghiệm trong mỗi mô hình của $T$, đó là giá trị của số hạng số này. Giá trị ấy có cùng một kiểu trên $\emptyset$ trong mọi mô hình, vì giá trị ấy thỏa mãn một công thức $\psi(x)$ khi và chỉ khi câu $\psi(\bar{5})$ thuộc $T$. Vậy công thức $x = \bar{5}$ quyết định toàn bộ kiểu $\operatorname{tp}(5)$: với mỗi $\psi \in \operatorname{tp}(5)$,
$$ T \models \forall x \, (x = \bar{5} \to \psi(x)) . $$
Vì $T \models \exists x \, (x = \bar{5})$, mỗi mô hình của $T$ thực hiện kiểu $\operatorname{tp}(5)$.

## Một kiểu mà một mô hình có thể bỏ qua

Đặt
$$ \Sigma(x) = \{\bar{n} < x : n \in \mathbb{N}\} . $$
Mỗi phần hữu hạn của $\Sigma$ có một nghiệm trong $\mathfrak{N}$, đó là một số lớn hơn số $n$ lớn nhất xuất hiện trong phần ấy. Vậy $\Sigma$ là một kiểu bộ phận của $T$. Trong một mô hình không chuẩn của $T$, mỗi phần tử không chuẩn đều thực hiện kiểu này, và những mô hình như vậy tồn tại (@thm:pa-nonstandard-exists). Mô hình $\mathfrak{N}$ bỏ qua kiểu này, vì không số tự nhiên nào lớn hơn mọi số tự nhiên.

Không công thức nào quyết định $\Sigma$ theo cách mà $x = \bar{5}$ quyết định $\operatorname{tp}(5)$. Giả sử $\varphi(x)$ là một $\mathcal{L}_A$-công thức thỏa mãn $T \models \exists x \, \varphi$ và $T \models \forall x \, (\varphi \to \sigma)$ với mỗi $\sigma \in \Sigma$. Khi đó $\mathfrak{N} \models \varphi(n)$ với một $n \in \mathbb{N}$ nào đó. Vì $\overline{n+1} < x$ thuộc $\Sigma$, ta được $\mathfrak{N} \models n + 1 < n$, mà điều này sai.

Vậy kiểu $\operatorname{tp}(5)$ có một công thức kéo theo toàn bộ kiểu, và mỗi mô hình đều thực hiện kiểu ấy. Kiểu $\Sigma$ không có công thức nào như vậy, và có một mô hình bỏ qua kiểu này. Mục 8.2 và 8.3 chứng minh rằng trong một ngôn ngữ đếm được, không còn khả năng nào khác.

## Các câu hỏi

Lý thuyết $T$ có nhiều mô hình đếm được: mô hình chuẩn, và các mô hình không chuẩn có kiểu thứ tự $\mathbb{N} + \mathbb{Q} \times \mathbb{Z}$ (@thm:pa-order-type). Trong số đó $\mathfrak{N}$ là mô hình nhỏ nhất, theo nghĩa là $\mathfrak{N}$ có một phép nhúng sơ cấp vào mỗi mô hình. Thật vậy, ánh xạ $n \mapsto \bar{n}^{\mathfrak{M}}$ bảo toàn mỗi công thức, vì $\mathfrak{N} \models \psi(n)$ khi và chỉ khi $\psi(\bar{n}) \in T$. Từ đó ta có các câu hỏi của chương.

1. Một mô hình đếm được có thể bỏ qua những kiểu nào? Mục 8.2 và 8.3 trả lời câu hỏi này.
2. Có phải mỗi lý thuyết đầy đủ đều có một mô hình nhỏ nhất theo nghĩa này không? Xem Mục 8.4. Một mô hình đếm được lớn nhất là một mô hình bão hòa, và Mục 8.5 cho biết khi nào có một mô hình như vậy.
3. Khi nào một lý thuyết có đúng một mô hình đếm được, sai khác một đẳng cấu? Mục 8.6 trả lời câu hỏi này.
4. Một lý thuyết đầy đủ có thể có bao nhiêu mô hình đếm được? Mục 8.7 và 8.8 đưa ra những câu trả lời một phần.
5. Ta có thể thêm vào một mô hình của số học các phần tử nằm trên mọi phần tử của mô hình, mà vẫn giữ nguyên lý thuyết của mô hình cùng với các phần tử của nó không? Mục 8.9 trả lời “có”.

::: check chk:omty-opening

1. Tìm một công thức $\varphi(x)$ có đúng một nghiệm trong mỗi mô hình của $T$, sao cho $\varphi(x) \to \bar{2} < x$ đúng trong mỗi mô hình.
2. Chỉ ra rằng $\{x \neq \bar{n} : n \in \mathbb{N}\}$ là một kiểu bộ phận của $T$ và rằng $\mathfrak{N}$ bỏ qua kiểu này.
3. Giải thích vì sao ánh xạ $n \mapsto \bar{n}^{\mathfrak{M}}$ là một phép nhúng sơ cấp từ $\mathfrak{N}$ vào mỗi mô hình $\mathfrak{M}$ của $T$, chứ không chỉ là một phép nhúng.
:::
