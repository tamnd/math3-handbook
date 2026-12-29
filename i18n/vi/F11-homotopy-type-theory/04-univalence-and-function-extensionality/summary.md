---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/summary.md
source_hash: "0187c1e2"
translator: agent
reviewed_by: ""
---

- Ánh xạ $\mathrm{idtoeqv} : (A = B) \to (A \simeq B)$ được định nghĩa bằng quy nạp đường và đưa $\mathrm{refl}_A$ tới $\mathrm{id}_A$. Thành phần thứ nhất của nó là phép vận chuyển trong $X \mapsto X$ (@lem:uafe-idtoeqv-transport).
- Tiên đề, mỗi vũ trụ một hằng, làm cho $\mathrm{idtoeqv}$ trở thành một tương đương với nghịch đảo $\mathrm{ua}$. Phép vận chuyển dọc theo $\mathrm{ua}(e)$ là $e$, sai khác một đường, không bao giờ nhờ phép tính, và phép vận chuyển ngược lại là $e^{-1}$, sai khác một đường (@lem:uafe-transport-ua, @ex:uafe-exchange).
- $\mathrm{ua}(\mathrm{id}_A) = \mathrm{refl}_A$, và $\mathrm{ua}(e) \bullet \mathrm{ua}(e') = \mathrm{ua}(e' \circ e)$, trước hết là $e$ rồi tới $e'$ (@prop:uafe-ua-laws). Vòng $\mathrm{ua}(\mathrm{exch})$ trong $\mathcal{U}_0$ không phải là $\mathrm{refl}$ (@prop:uafe-universe-not-set, @fig:uafe-two-loops).
- Các tương đương xuất phát từ $A$ tạo thành một kiểu co rút được, nên một phát biểu về mọi $e : A \simeq B$ suy ra từ trường hợp $\mathrm{id}_A$ của nó (@thm:uafe-equivalence-induction).
- Phép hợp thành với một tương đương áp dụng sau là một tương đương giữa các kiểu hàm (@lem:uafe-postcompose). Tích của các kiểu co rút được cũng co rút được (@thm:uafe-weak-funext), và $\mathrm{happly} : (f = g) \to (f \sim g)$ là một tương đương (@thm:uafe-funext). Không bước nào dùng tính ngoại diên. Phép hợp thành với một tương đương áp dụng trước, và một tương đương tại mỗi điểm của một tích, cho các tương đương (@cor:uafe-precompose, @cor:uafe-pi-fibrewise).
- Với một ánh xạ cố định, $\mathrm{biinv}(f)$, $\mathrm{isHAE}(f)$ và $\mathrm{isContrMap}(f)$ co rút được ngay khi chúng có một phần tử, và các ánh xạ giữa chúng là các tương đương (@thm:uafe-equivalence-property). Hai tương đương có cùng các giá trị thì bằng nhau (@cor:uafe-equal-maps). Các nghịch đảo kèm hai đồng luân thì khác (@rem:uafe-qinv).
- Ánh xạ chọn là một tương đương (@prop:uafe-choice). Các ánh xạ đi ra từ $\mathbf{0}$, $\mathbf{1}$, $A + B$ và các kiểu $\Sigma$, và các ánh xạ đi vào một tích thớ, có các tính chất phổ dụng của chúng (@prop:uafe-universal, @prop:uafe-pullback-universal). Điều tương tự đúng cho các ánh xạ phụ thuộc đi ra từ các phép tạo kiểu (@cor:uafe-universal-dependent).
- Các họ trên $A$ và các ánh xạ đi vào $A$ tương ứng với nhau, qua các thớ và các không gian toàn phần (@thm:uafe-families-maps).
- Phép vận chuyển một cấu trúc dọc theo $\mathrm{ua}(e)$ được tính nhờ một ánh xạ bất kỳ đúng tại ánh xạ đồng nhất (@prop:uafe-transport-structure). Dọc theo phép đổi chỗ, phép “và” đi tới phép “hoặc” (@ex:uafe-and-or).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{ua}$ | nghịch đảo của idtoeqv do tính đơn trị cho | @sec:uafe-univalence |
| $e' \circ e$ | hợp thành của các tương đương $e$ và $e'$, trước hết là $e$ | @sec:uafe-univalence |
| $\mathrm{happly}$ | ánh xạ đưa một đường $h : f = g$ tới đồng luân $x \mapsto \mathrm{ap}_{\mathrm{ev}_x}(h)$ | @sec:uafe-funext |
| $\mathrm{funext}$ | nghịch đảo của happly do tính đơn trị cho, từ các đồng luân tới các đường giữa các hàm | @sec:uafe-funext |
| $\mathrm{linv}(f)$ | kiểu của các nghịch đảo trái của $f$ cùng với các đồng luân của chúng | @sec:uafe-property |
| $\mathrm{rinv}(f)$ | kiểu của các nghịch đảo phải của $f$ cùng với các đồng luân của chúng | @sec:uafe-property |
| $e^{-1}$ | ánh xạ nghịch đảo trái của một tương đương $e$ | @sec:uafe-univalence |
