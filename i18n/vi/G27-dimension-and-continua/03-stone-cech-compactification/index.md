---
title: "Compact hóa Stone-Čech"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/index.md
source_hash: "66b4b6bf"
translator: agent
reviewed_by: ""
---

Một không gian không compact có thể nằm trù mật trong nhiều không gian compact. Khoảng mở $(0, 1)$ nằm trong một đường tròn, trong đoạn đóng và trong bao đóng của một đường cong sin, và mỗi không gian ấy cho phép những hàm bị chặn khác nhau mở rộng lên nó (@fig:stch-opening).

::: figure fig:stch-opening {fig=g27-stch-opening width=0.95}
Ba compact hóa của $(0, 1)$. Bên trái, đường tròn thêm một điểm. Ở giữa, đoạn $[0, 1]$ thêm hai điểm. Bên phải, bao đóng của đường cong $t \mapsto (t, \sin(1/t))$ thêm một đoạn thẳng tại $t = 0$ và một điểm tại $t = 1$, và hàm $\sin(1/t)$ mở rộng được lên bao đóng đó.
:::

Compact hóa Stone-Čech $\beta X$ là compact hóa lớn nhất, và mỗi hàm bị chặn đều mở rộng được lên nó. Chương này dựng nó từ các họ cực đại gồm những tập không điểm, rồi nghiên cứu nó. Các câu hỏi về $\beta \mathbb{N} \setminus \mathbb{N}$ chẳng mấy chốc đã vượt ra ngoài các tiên đề thông thường của lý thuyết tập hợp.

## Mục tiêu

Học xong chương này, bạn có thể:

- chỉ ra rằng một compact hóa là $\beta X$ khi và chỉ khi $X$ nhúng C* trong nó;
- dựng $\beta X$ từ các z-siêu lọc, và tìm bao đóng của các tập không điểm trong nó;
- chứng minh rằng $\beta \mathbb{N}$ có $2^{\mathfrak{c}}$ điểm và không có dãy hội tụ nào ngoài các dãy hằng kể từ một chỉ số nào đó;
- chứng minh rằng phần dư của nửa đường thẳng là một continuum Hausdorff, và rằng $\beta [0, \omega_1) = [0, \omega_1]$;
- dựng compact hóa Wallman, và chỉ ra rằng nó là $\beta X$ khi $X$ chuẩn tắc.

## Kiến thức cần có

Từ G1, bạn cần [[completely-regular-space|không gian chính quy hoàn toàn]] (@def:ury-completely-regular, @prop:ury-hierarchy), [[normal-space|không gian chuẩn tắc]] và bổ đề Urysohn (@def:sax-normal, @thm:ury-urysohn), định lý mở rộng Tietze (@thm:ury-tietze), phép nhúng vào một khối lập phương (@thm:ury-cube-embedding) và tính compact qua các tập đóng (@thm:tcpt-fip). Bạn cần [[stone-cech-compactification|compact hóa Stone-Čech]] cùng tính duy nhất của nó (@def:tych-stone-cech, @thm:tych-stone-cech), mô hình của $\beta \mathbb{N}$ bằng các siêu lọc (@thm:tych-beta-n), và [[one-point-compactification|compact hóa một điểm]] (@thm:tcpt-one-point). Từ F3, bạn cần [[zorn-lemma|bổ đề Zorn]] (@thm:cho-zorn), [[set-ultrafilter|siêu lọc]] (@def:club-ultrafilter, @thm:club-ultrafilter-exists) và bản số $\mathfrak{c}$ (@prop:crd-continuum).
