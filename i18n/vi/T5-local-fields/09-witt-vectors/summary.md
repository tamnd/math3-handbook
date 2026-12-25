---
title: "Tóm tắt"
source: content/T5-local-fields/09-witt-vectors/summary.md
source_hash: "f61e0ebc"
translator: agent
reviewed_by: ""
---

- Số nhớ của $[a] + [b]$ là một đa thức theo các căn bậc $p$ của $a$ và $b$ (@prop:lwit-carry). Khi viết $x = \sum [x_i^{1/p^i}]p^i$, các căn biến mất, và các thành phần của một tổng là các giá trị của các đa thức.
- Với mỗi $\Phi \in \mathbb{Z}[X, Y]$, có đúng một dãy đa thức $\Phi_n$ trên $\mathbb{Z}$ với $w_n(\Phi_0, \dots, \Phi_n) = \Phi(w_n(X), w_n(Y))$ (@thm:lwit-integral). Lý do là tiêu chuẩn Dwork (@lem:lwit-dwork).
- Với mỗi vành $A$, tập $W(A)$ là một vành, và mỗi ánh xạ $w_n: W(A) \to A$ là một đồng cấu (@thm:lwit-ring). Ta chứng minh các đồng nhất thức trong các vành đa thức trên $\mathbb{Z}$, vì ở đó ánh xạ ma là đơn ánh.
- Các đẳng thức $FV = p$, $V(F(x)y) = xV(y)$ và $[ab] = [a][b]$ luôn đúng. Nếu $pA = 0$ thì $F$ nâng các thành phần lên lũy thừa bậc $p$ và $VF = p$ (@prop:lwit-frobenius).
- Với một vành hoàn chỉnh $A$ có đặc số $p$, vành $W(A)$ là $p$-vành ngặt duy nhất với vành thặng dư $A$, và mỗi ánh xạ có đúng một ánh xạ nâng (@thm:lwit-perfect, @thm:lwit-universal). Nói riêng, $W(\mathbb{F}_p) = \mathbb{Z}_p$ (@cor:lwit-unramified). Với một trường hoàn chỉnh $k$, vành $W(k)$ là một vành định giá rời rạc đầy đủ với phần tử đơn trị hóa $p$ (@cor:lwit-dvr).
- Trong đặc số hỗn hợp với trường thặng dư hoàn chỉnh $k$, ta có $\mathcal{O}_K = W(k)[\Pi]$, trong đó $\Pi$ là một nghiệm của một đa thức Eisenstein bậc $e_K$ (@thm:lwit-mixed).
- Số hạng tử của $S_n$ tăng nhanh. Với một trường hữu hạn, @alg:lwit-add tính các tổng bằng các chữ số Teichmüller.
- Các mở rộng cyclic bậc $p^n$ trong đặc số $p$ đến từ phương trình $F(y) - y = a$ với $a_0 \notin \wp(K)$ (@thm:lwit-artin-schreier).
- Các dãy căn bậc $p$ trong $\mathbb{C}_p$ lập thành một vành hoàn chỉnh $R$ có đặc số $p$ (@prop:lwit-tilt), và có một toàn ánh từ $W(R)$ lên vành định giá của $\mathbb{C}_p$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $w_n$ | đa thức Witt thứ $n$, và thành phần ma thứ $n$ của một vectơ Witt | @sec:lwit-polynomials |
| $S_n$ | đa thức cho thành phần thứ $n$ của một tổng | @sec:lwit-polynomials |
| $P_n$ | đa thức cho thành phần thứ $n$ của một tích | @sec:lwit-polynomials |
| $I_n$ | đa thức cho thành phần thứ $n$ của phần tử đối | @sec:lwit-polynomials |
| $W(A)$ | vành các vectơ Witt trên vành $A$ | @sec:lwit-ring |
| $W_n(A)$ | vành các vectơ Witt cắt cụt có độ dài $n$ | @sec:lwit-ring |
| $V$ | toán tử Verschiebung, phép dịch các thành phần sang phải | @sec:lwit-frobenius |
| $F$ | Frobenius của vành các vectơ Witt | @sec:lwit-frobenius |
| $[a]$ | vectơ Witt có thành phần đầu tiên là $a$ và mọi thành phần khác là 0 | @sec:lwit-frobenius |
| $\wp$ | ánh xạ $y \mapsto F(y) - y$ trên các vectơ Witt | @sec:lwit-artin-schreier |
| $\theta$ | ánh xạ của Fontaine từ $W(R)$ đến vành định giá của $\mathbb{C}_p$ | @sec:lwit-view |
| $K^\flat$ | bản nghiêng của một trường perfectoid $K$ | @sec:lwit-view |
