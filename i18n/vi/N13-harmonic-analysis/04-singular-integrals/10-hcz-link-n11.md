---
title: "Liên kết: phương trình eliptic trong N11"
source: content/N13-harmonic-analysis/04-singular-integrals/10-hcz-link-n11.md
source_hash: "111d6d1a"
translator: agent
reviewed_by: ""
---

Mục này cho thấy N11 dùng định lý của chương này như thế nào. Không phần nào sau đây phụ thuộc vào nó.

## Hệ số, miền và giá trị biên {#sec:hcz-n11-link link=N11}

Cận @eq:hcz-second-derivatives là cho phương trình $\Delta u = f$ trên toàn bộ $\mathbb{R}^n$. N11 cần nó cho $L u = \sum_{i,j} a_{ij} \, \partial_i \partial_j u = f$, ở đó các hệ số phụ thuộc vào $x$. Cho $1 < p < \infty$, cho $C = \lVert H \rVert_p^2$, và giả sử $|a_{ij}(x) - \delta_{ij}| \le \eta$ với mọi $x$, ở đó $\delta_{ij}$ là các phần tử của ma trận đơn vị. Với $u \in \mathcal{S}(\mathbb{R}^n)$ gọi $D$ là số lớn nhất trong các chuẩn $\lVert \partial_i \partial_j u \rVert_p$. Vì $\Delta u = Lu - \sum (a_{ij} - \delta_{ij}) \, \partial_i \partial_j u$,
$$ D \le C \lVert \Delta u \rVert_p \le C \lVert Lu \rVert_p + n^2 \eta \, C D . $$
Nếu $n^2 \eta C \le \frac12$, thì $D \le 2C \lVert Lu \rVert_p$. Đây là bước đầu tiên của N11. Nếu các $a_{ij}$ liên tục, chúng gần như là hằng số trên các hình cầu nhỏ. Một phép đổi biến tuyến tính biến một ma trận hằng xác định dương thành ma trận đơn vị. N11 ghép các hình cầu như vậy lại, và xử lý các miền và các giá trị biên. Nó lấy các tích phân kỳ dị từ chương này.
