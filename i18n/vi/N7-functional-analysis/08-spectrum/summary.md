---
title: Tóm tắt
source: content/N7-functional-analysis/08-spectrum/summary.md
source_hash: "a7b97d13"
translator: agent
reviewed_by: ""
---

- Các toán tử $V$, $S$ và $M$ không có trị riêng, nhưng $z - T$ không có nghịch đảo bị chặn với một số $z$ nào đó (@sec:sptr-examples).
- Toán tử liên hợp trong không gian Hilbert thỏa mãn $\langle T^* y, x \rangle = \langle y, T x \rangle$ (@def:sptr-hilbert-adjoint), với $\lVert T^* \rVert = \lVert T \rVert$ và $\lVert T^* T \rVert = \lVert T \rVert^2$ (@thm:sptr-adjoint). Hạt nhân của $T^*$ là phần bù trực giao của ảnh của $T$ (@prop:sptr-kernel-range). Trên một không gian Banach, ánh xạ đối ngẫu $T'$ là toán tử liên hợp (@def:sptr-banach-adjoint).
- Phổ là tập đóng và nằm trong đĩa bán kính $\lVert T \rVert$ (@thm:sptr-closed-bounded). Nó tách thành phổ điểm, phổ liên tục và phổ dư (@def:sptr-parts), và biên của nó gồm các trị riêng xấp xỉ (@prop:sptr-boundary). Các phép dịch có phổ là đĩa đóng, còn $M$ có phổ $[0, 1]$ (@prop:sptr-shift, @prop:sptr-left-shift, @prop:sptr-multiplication).
- Nhờ đẳng thức giải thức và các phương trình Cauchy-Riemann, các giá trị trung bình của $f(R(z) x)$ trên các đường tròn không phụ thuộc vào bán kính (@lem:sptr-cauchy-riemann). Vậy phổ của một toán tử trên một không gian Banach phức $X \ne \{0\}$ khác rỗng (@thm:sptr-nonempty).
- Bán kính phổ là $r(T) = \lim_n \lVert T^n \rVert^{1/n}$ (@thm:sptr-gelfand), và $\sigma(p(T)) = p(\sigma(T))$ với các đa thức $p$ (@prop:sptr-polynomial-mapping). Toán tử Volterra có $\sigma(V) = \{ 0 \}$ (@prop:sptr-volterra).
- Phổ của một toán tử tự liên hợp nằm giữa cận dưới đúng và cận trên đúng của $\langle x, T x \rangle$ trên các vectơ đơn vị, và chứa cả hai số này (@thm:sptr-self-adjoint). Với $T$ tự liên hợp, cận trên đúng của $|\langle x, T x \rangle|$ trên các vectơ đơn vị là $\lVert T \rVert$ (@prop:sptr-numerical-norm). Một toán tử chuẩn tắc không có phổ dư, và $r(T) = \lVert T \rVert$ (@thm:sptr-normal-radius).
- Trên không gian Hardy $H^2$, phép dịch là phép nhân với $z$, và các vectơ riêng của phép dịch trái là $1/(1 - w z)$. Một hàm chỉnh hình bị chặn trên đĩa và không đồng nhất bằng $0$ là tích của một tích Blaschke với một hàm bị chặn không có không điểm (@prop:sptr-blaschke-factorization).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T^{*}$ | toán tử liên hợp trong không gian Hilbert của $T$ | @sec:sptr-adjoint |
| $T'$ | toán tử liên hợp trong không gian Banach, ánh xạ đối ngẫu của $T$ | @sec:sptr-adjoint |
| $\sigma(T)$ | phổ của $T$ | @sec:sptr-spectrum |
| $R(z)$ | giải thức $(z - T)^{-1}$ | @sec:sptr-spectrum |
| $\sigma_p(T)$ | phổ điểm của $T$ | @sec:sptr-spectrum |
| $\sigma_c(T)$ | phổ liên tục của $T$ | @sec:sptr-spectrum |
| $\sigma_r(T)$ | phổ dư của $T$ | @sec:sptr-spectrum |
| $r(T)$ | bán kính phổ của $T$ | @sec:sptr-radius |
| $W(T)$ | miền giá trị số của $T$ | @sec:sptr-self-adjoint |
