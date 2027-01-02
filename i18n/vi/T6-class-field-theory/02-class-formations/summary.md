---
title: "Tóm tắt"
source: content/T6-class-field-theory/02-class-formations/summary.md
source_hash: "f631d910"
translator: agent
reviewed_by: ""
---

- Với một trường hữu hạn, $H^1 = 0$ và $H^2(G, \mathbb{Z})$ là nhóm cyclic cấp $\lvert G \rvert$ với mỗi tầng, với một phần tử sinh mà Frobenius cố định (@eq:clfm-model-groups).
- Có đúng một họ các tích cup $\widehat{H}^p(G, A) \times \widehat{H}^q(G, B) \to \widehat{H}^{p+q}(G, A \otimes B)$ với mọi $p, q \in \mathbb{Z}$ có ba tính chất (@thm:clfm-cup). Tích này tự nhiên, bằng $a \otimes b$ ở bậc $0$, và giao hoán với $\delta$ sai khác dấu $(-1)^p$. Nó kết hợp và giao hoán phân bậc, và nó tương thích với ánh xạ hạn chế, ánh xạ đối hạn chế và phép liên hợp (@prop:clfm-cup-rules).
- Ở các bậc thấp, các tích có các đối chu trình tường minh (@lem:clfm-low-degrees). Với một nhóm cyclic, tính tuần hoàn là tích cup với một phần tử sinh của $H^2(G, \mathbb{Z})$ (@prop:clfm-periodic-cup). Với $G$ cấp $n$, $\bar g \cup \delta\chi$ là lớp của $n\tilde\chi(g)$ trong $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n$, trong đó $\tilde\chi(g)$ là một phần tử nâng của $\chi(g)$ (@prop:clfm-character-cup).
- Định lý của Tate: nếu $H^1(H, C) = 0$ và $H^2(H, C)$ là nhóm cyclic cấp $\lvert H \rvert$ với phần tử sinh $\operatorname{res} u$ với mọi nhóm con $H$, thì $a \mapsto a \cup u$ là một đẳng cấu $\widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, C)$ ở mọi bậc (@thm:clfm-tate). Chứng minh dùng môđun tách $C(u)$ (@def:clfm-splitting-module). Ở bậc $-2$ định lý cho $G^{\mathrm{ab}} \cong C^G/N_GC$ (@cor:clfm-tate-ab).
- Một thành hệ lớp là một nhóm profinite $G$ cùng với một môđun rời rạc $C$, với $H^1(L/K) = 0$ và các đẳng cấu bất biến $H^2(L/K) \to \frac{1}{[L : K]}\mathbb{Z}/\mathbb{Z}$ tương thích với ánh xạ nâng và ánh xạ hạn chế (@def:clfm-formation). Môđun tầm thường $\mathbb{Z}$ trên $\widehat{\mathbb{Z}}$ là một thành hệ lớp như vậy (@ex:clfm-zhat).
- Lớp cơ bản $u_{L/K}$ có bất biến $\frac{1}{[L : K]}$ (@def:clfm-fundamental-class). Ánh xạ hạn chế, ánh xạ nâng và ánh xạ đối hạn chế tác động lên nó theo các quy tắc của @prop:clfm-fundamental-class, và bất biến giao hoán với ánh xạ đối hạn chế (@prop:clfm-cor).
- Ánh xạ thuận nghịch $\operatorname{rec}_{L/K}\colon C_K/N_{L/K}C_L \to \operatorname{Gal}(L/K)^{\mathrm{ab}}$ là nghịch đảo của $\bar g \mapsto \bar g \cup u_{L/K}$ (@def:clfm-reciprocity). Nó là một đẳng cấu (@thm:clfm-reciprocity), và $\chi(\operatorname{rec}_{L/K}(a)) = \operatorname{inv}_{L/K}(a \cup \delta\chi)$ (@prop:clfm-character-formula). Với các trường hữu hạn, nó gửi $1$ đến Frobenius (@ex:clfm-zhat-rec).
- Ánh xạ thuận nghịch tương thích với các phép chiếu, với các chuẩn và các phép bao hàm, với các phép bao hàm và đồng cấu chuyển, và với phép liên hợp (@thm:clfm-functorial).
- Một nhóm chuẩn chỉ thấy mở rộng con abel lớn nhất (@thm:clfm-norm-limitation). Trên các tầng abel hữu hạn, $L \mapsto N_{L/K}C_L$ đảo ngược các bao hàm, gửi các trường hợp thành đến các giao và các giao đến các tổng, và mọi nhóm con chứa một nhóm chuẩn đều là một nhóm chuẩn (@prop:clfm-lattice). Không dùng định lý tồn tại nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $k_n$ | mở rộng bậc $n$ của một trường hữu hạn $k$ | @sec:clfm-opening |
| $a \cup b$ | tích cup của các lớp đối đồng điều Tate ở mọi bậc | @sec:clfm-cup |
| $\bar g$ | lớp trong $\widehat{H}^{-2}(G, \mathbb{Z})$ của một phần tử $g \in G$ | @sec:clfm-cup |
| $C(u)$ | môđun tách của một lớp $u \in H^2(G, C)$ | @sec:clfm-tate-theorem |
| $G_K$ | nhóm con mở của $G$ thuộc về trường $K$ | @sec:clfm-class-formations |
| $C_K$ | các phần tử bất biến $C^{G_K}$ | @sec:clfm-class-formations |
| $\operatorname{Gal}(L/K)$ | nhóm $G_K/G_L$ của một tầng chuẩn tắc $L/K$ | @sec:clfm-class-formations |
| $H^q(L/K)$ | nhóm $H^q(\operatorname{Gal}(L/K), C_L)$ | @sec:clfm-class-formations |
| $N_{L/K}$ | chuẩn $C_L \to C_K$ | @sec:clfm-class-formations |
| $\operatorname{inv}_{L/K}$ | bất biến $H^2(L/K) \to \frac{1}{[L : K]}\mathbb{Z}/\mathbb{Z}$ | @sec:clfm-class-formations |
| $u_{L/K}$ | lớp cơ bản của một tầng chuẩn tắc | @sec:clfm-class-formations |
| $K_m$, $F_{K_m}$ | trường với $G_{K_m} = m\widehat{\mathbb{Z}}$, và Frobenius của nó | @sec:clfm-class-formations |
| $\operatorname{rec}_{L/K}$ | ánh xạ thuận nghịch của một tầng chuẩn tắc | @sec:clfm-reciprocity |
| $\mathcal{N}(L)$ | nhóm chuẩn $N_{L/K}C_L$ của một tầng abel hữu hạn | @sec:clfm-norm-groups |
