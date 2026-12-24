---
title: "Các iđêan vết và định luật Weyl cho toán tử Laplace Dirichlet"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/index.md
source_hash: "d4fad474"
translator: agent
reviewed_by: ""
---

Cho $U \subset \mathbb{R}^n$ là một tập mở có độ đo hữu hạn, và cho $\lambda_1 \le \lambda_2 \le \cdots$ là các trị riêng của $-\Delta_U$. Vết $\sum_k e^{-t\lambda_k}$ của $e^{t\Delta_U}$ có dáng điệu như $|U| / (4\pi t)^{n/2}$ khi $t \to 0$, và với một hình vuông, các số hạng tiếp theo cho thấy biên và các góc (@fig:trid-opening). Chương này dựng vết từ các giá trị kỳ dị, rồi từ dáng điệu của vết suy ra định luật Weyl cho mọi tập mở có độ đo hữu hạn.

::: figure fig:trid-opening {fig=n12-trid-opening width=0.95}
(a) Vết nhiệt của hình vuông cạnh $\pi$ (nét liền) so với một, hai và ba số hạng đầu của @eq:trid-square-trace (nét đứt). (b) Lôgarit cơ số 10 của các sai số. Với ba số hạng, sai số là $7 \cdot 10^{-5}$ tại $t = 1$ và nhỏ hơn $10^{-20}$ khi $t \le 0.2$.
:::

## Mục tiêu

Sau chương này bạn có thể:

- dùng các lớp Schatten, bất đẳng thức Hölder và tính đối ngẫu;
- tính một vết trong một cơ sở trực chuẩn bất kỳ;
- đếm các trạng thái liên kết bằng nguyên lý Birman-Schwinger;
- tìm vết nhiệt với sai số $O(\sqrt t)$ và suy ra định luật Weyl;
- chặn dưới các tổng trị riêng Dirichlet, và tính các vết nhiệt.

## Kiến thức cần có

Từ các Chương 4 đến 9: các giải thức compact, toán tử Laplace Dirichlet $-\Delta_U$ (@def:qfrm-dirichlet-laplacian), sự trội của các toán tử nhiệt (@prop:qfrm-domination), $-\Delta + V$ và hàm đếm (@def:mmax-counting-function). Từ N7: các giá trị kỳ dị và các toán tử lớp vết. Từ N8: biến đổi Fourier, nhân nhiệt $K_t$ và đẳng thức theta (@thm:psum-theta).

Như trong Chương 8, $\langle x, y \rangle$ tuyến tính theo $y$, và $-\Delta$ là nhân tử $4\pi^2 |\xi|^2$. Ký hiệu $\omega_n$ chỉ thể tích của hình cầu đơn vị trong $\mathbb{R}^n$, và $\lambda_k = \mu_k(-\Delta_U)$. Ta viết $J$ cho toán tử Volterra, mà N7 gọi là $V$.
