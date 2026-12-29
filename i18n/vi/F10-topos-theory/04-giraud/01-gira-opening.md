---
title: "Nhận ra một topos"
source: content/F10-topos-theory/04-giraud/01-gira-opening.md
source_hash: "9a9e0cc4"
translator: agent
reviewed_by: ""
---

Chương 3 đã dựng một topos Grothendieck từ một site. Thường thì một phạm trù đến mà không có site nào, và ta muốn biết nó có phải là một topos không. Mục này thử hai phép thử trên năm phạm trù: các tập hợp, các đồ thị, các nhóm abel, các không gian và các bó trên đường thẳng.

## Hai phép thử

*Các tổng.* Một ánh xạ $f \colon X \to A \sqcup B$ vào một tổng phải chia $X$ thành hai phần: các điểm đi vào $A$ và các điểm đi vào $B$. Trong $\mathsf{Set}$ hai phần này là $f^{-1}(A)$ và $f^{-1}(B)$. Chúng rời nhau, và $X$ là tổng của chúng. Điều này cũng đúng cho các đồ thị tại mỗi giai đoạn, và cho các bó trên $\mathbb{R}$ trên mỗi tập mở.

Trong $\mathsf{Ab}$ phép thử không đạt. Tổng của $\mathbb{Z}$ và $\mathbb{Z}$ là $\mathbb{Z} \oplus \mathbb{Z}$, và đường chéo $n \mapsto (n, n)$ đi vào tổng này. Phần của $\mathbb{Z}$ đi vào hạng tử thứ nhất $\mathbb{Z} \oplus 0$ là $0$, và phần đi vào hạng tử thứ hai cũng là $0$. Tổng của hai phần là $0$, không phải $\mathbb{Z}$. Trong $\mathsf{Top}$ phép thử đạt, vì các tổng là các hợp rời.

*Các thương.* Một ánh xạ thương phải được xác định bởi các cặp mà nó đồng nhất. Với một toàn ánh $q \colon A \to B$ giữa các tập hợp, cho $K$ là tập các cặp $(a, a')$ sao cho $q(a) = q(a')$. Khi đó $B$ là $A$ chia cho quan hệ tương đương $K$, và mỗi quan hệ tương đương trên $A$ là tập $K$ của ánh xạ thương của nó. Các đồ thị và các bó trên $\mathbb{R}$ cũng đạt phép thử này, bằng cùng lập luận tại mỗi giai đoạn, rồi thêm phép bó hóa cho các bó.

Trong $\mathsf{Top}$ phép thử không đạt. Ánh xạ đồng nhất từ $\{0, 1\}$ với tôpô rời rạc đến $\{0, 1\}$ với tôpô thô là liên tục và là toàn ánh. Nó không đồng nhất hai điểm nào. Thương của không gian rời rạc theo quan hệ bằng nhau là không gian rời rạc, nên ánh xạ này không phải là thương theo các cặp của nó. Mục 4.3 cho một khuyết điểm tệ hơn của $\mathsf{Top}$: một quan hệ tương đương không là tập $K$ của ánh xạ nào. Trong $\mathsf{Ab}$ phép thử đạt. Mỗi toàn ánh giữa các nhóm abel là thương theo hạt nhân của nó, và mỗi nhóm con của $A \oplus A$ là một quan hệ tương đương thì đến từ một nhóm con của $A$.

## Hai phép thử có đủ không?

Hai phép thử, ở các dạng chính xác của Mục 4.2 và 4.3, đúng trong mỗi topos Grothendieck. Định lý Giraud nói rằng chúng là đủ, cùng với hai điều kiện nữa: các giới hạn hữu hạn tồn tại, và một tập các vật phát hiện mỗi ánh xạ. Điều kiện thứ hai là một điều kiện về kích thước. Một site phải nhỏ, và tập các vật sinh cho các vật của site.

Chứng minh tìm một site bên trong phạm trù. Các vật của site là các phần tử của tập sinh, và các phủ của nó là các họ toàn cấu đồng thời. Mục 4.5 chỉ ra rằng phạm trù nhúng vào phạm trù các bó trên site này, và Mục 4.6 dán lại mỗi bó từ các vật sinh, nhờ hai phép thử.

Định lý có ba kiểu ứng dụng. Nó chỉ ra rằng một phạm trù là một topos mà không cần có sẵn một site, như cho các phạm trù lát cắt ở Mục 4.7 và cho các khung ở Mục 4.8. Nó cho các liên hợp qua định lý hàm tử liên hợp đặc biệt. Và các điều kiện của nó chỉ ra nhanh rằng một phạm trù không phải là topos, như Mục 4.9 làm cho sáu phạm trù.
