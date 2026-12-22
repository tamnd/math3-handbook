---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/04-ramification/summary.md
source_hash: "3d33a506"
translator: agent
reviewed_by: ""
---

- Với một mở rộng $L$ của $K$, tổng của các $e_if_i$ trên các nguyên tố của $L$ trên $\mathfrak{p}$ là $[L : K]$ (@thm:ramk-fundamental).
- Nếu $p$ không chia hết chỉ số của $a$ thì các nhân tử của đa thức tối tiểu của $a$ modulo $p$ cho các nguyên tố trên $p$ cùng với $e$ và $f$ của chúng (@thm:ramk-kummer-dedekind). Tiêu chuẩn Dedekind quyết định từ cùng các nhân tử đó rằng $p$ có chia hết chỉ số hay không (@thm:ramk-criterion).
- Trong một trường mà $2$ phân rã thành ba nguyên tố có chuẩn $2$, không số nguyên nào có chỉ số lẻ (@prop:ramk-no-power-basis).
- Một số nguyên tố $p$ phân nhánh trong $K$ khi và chỉ khi $p$ chia hết $d_K$ (@thm:ramk-discriminant).
- Iđêan sai phân là nghịch đảo của đối ngẫu của $\mathcal{O}_L$ đối với vết. $\operatorname{N}\mathfrak{D}_K = \lvert d_K \rvert$ (@thm:ramk-different-norm). Số mũ của $\mathfrak{P}$ ít nhất là $e - 1$, và nó là $e - 1$ khi và chỉ khi đặc số của trường thặng dư không chia hết $e$ (@thm:ramk-different-exponent). Các iđêan sai phân nhân với nhau trong một tháp (@cor:ramk-tower).
- Trong một mở rộng Galois, nhóm hoán vị bắc cầu các nguyên tố trên $\mathfrak{p}$, và $efg = [L : K]$ (@thm:ramk-transitive). Nhóm phân rã có cấp $ef$ và nhóm quán tính có cấp $e$ (@prop:ramk-decomposition).
- Một $\mathfrak{P}$ không phân nhánh có một phần tử Frobenius cấp $f$ (@def:ramk-frobenius). Trên các nghiệm của một đa thức, độ dài các chu trình của nó là bậc của các nhân tử modulo $p$ (@prop:ramk-cycles).
- Trong $\mathbb{Q}(\zeta_n)$ với $p \nmid n$ phần tử Frobenius là $\zeta_n \mapsto \zeta_n^p$, và $f$ là cấp của $p$ modulo $n$ (@thm:ramk-cyclotomic). Trên trường $\mathbb{Q}(\sqrt{q^*})$ đây là luật thuận nghịch bậc hai (@thm:ramk-reciprocity).
- Nếu bao đóng Galois của $K$ không abel trên $\mathbb{Q}$ thì không phương trình đồng dư nào quyết định những số nguyên tố nào phân rã hoàn toàn trong $K$ (@prop:ramk-no-congruence).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(\mathfrak{P}/\mathfrak{p})$, $f(\mathfrak{P}/\mathfrak{p})$ | chỉ số phân nhánh và bậc thặng dư của $\mathfrak{P}$ trên $\mathfrak{p}$ | @sec:ramk-efg |
| $g$ | số các nguyên tố trên $\mathfrak{p}$ | @sec:ramk-efg |
| $\mathfrak{f}$ | dẫn tử của một thứ tự | @sec:ramk-kummer-dedekind |
| $\mathcal{O}_L^{\vee}$ | đối ngẫu của $\mathcal{O}_L$ đối với vết | @sec:ramk-different |
| $\mathfrak{D}_{L/K}$, $\mathfrak{D}_K$ | iđêan sai phân của $L$ trên $K$, và của $K$ trên $\mathbb{Q}$ | @sec:ramk-different |
| $D(\mathfrak{P})$, $I(\mathfrak{P})$ | nhóm phân rã và nhóm quán tính của $\mathfrak{P}$ | @sec:ramk-galois |
| $L^D$, $L^I$ | các trường cố định của các nhóm này | @sec:ramk-galois |
| $\operatorname{Frob}_{\mathfrak{P}}$ | phần tử Frobenius của $\mathfrak{P}$ | @sec:ramk-frobenius |
| $\sigma_a$ | tự đẳng cấu $\zeta_n \mapsto \zeta_n^a$ | @sec:ramk-frobenius |
| $q^*$ | số nguyên tố $q$ với dấu $(-1)^{(q-1)/2}$ | @sec:ramk-frobenius |
