document.addEventListener('DOMContentLoaded', function() {
    // Obtener el {{ producto }}
    const producto = document.getElementById('producto');

    // Product status switch
    const statusSwitch = document.getElementById('statusSwitch');
    statusSwitch.addEventListener('change', function() {
        const formData = new FormData();
        formData.append('status', this.checked ? '1' : '0');
        formData.append('id_producto', producto.getAttribute('id_producto'));

        
        fetch(this.getAttribute('url'), {
            method: 'POST',
            body: formData
        })
	    .then(response => response.json())
	    .then(json => {
                if (json.success) {
		    const status = json.data.status;
		    producto.className = `card-header ${ status ? 'bg-dark' : 'bg-secondary' } bg-gradient text-white`
		    const statusText = status ? 'Activo' : 'Inactivo';
		    const label = document.querySelector('label[for="statusSwitch"]');
		    if (label) label.innerHTML = `${statusText}`;
		}
	    });
    });
    
    // Delete button handler
    const deleteBtn = document.getElementById('deleteBtn');
    if (deleteBtn && !deleteBtn.disabled) {
        deleteBtn.addEventListener('click', function() {
            new bootstrap.Modal(document.getElementById('deleteConfirmModal')).show();
        });
    }
    
    // Article search with autocomplete
    const articleSearch = document.getElementById('articleSearch');
    const suggestionsList = document.getElementById('suggestionsList');
    const selectedArticleId = document.getElementById('selectedArticleId');
    const submitBtn = document.getElementById('submitIngredientBtn');
    
    let searchTimeout;
    
    if (articleSearch) {
        articleSearch.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            const query = this.value.trim();
            
            if (query.length < 2) {
                suggestionsList.style.display = 'none';
                return;
            }
            
            searchTimeout = setTimeout(() => {
                fetch(`{{ url_for('inventario.get_articulos', nombres_articulos="") }}?q=${encodeURIComponent(query)}`)
                    .then(response => response.json())
                    .then(data => {
                        suggestionsList.innerHTML = '';
                        if (data.length > 0) {
                            data.forEach(article => {
                                const item = document.createElement('a');
                                item.href = '#';
                                item.className = 'list-group-item list-group-item-action';
                                item.innerHTML = `
                                    <div class="d-flex justify-content-between align-items-center">
                                        <div>
                                            <strong>${article.nombre}</strong>
                                            <small class="text-muted d-block">Stock: ${article.stock} ${article.unidad}</small>
                                        </div>
                                        <span class="badge bg-secondary">$${article.precio_compra}</span>
                                    </div>
                                `;
                                item.addEventListener('click', (e) => {
                                    e.preventDefault();
                                    articleSearch.value = article.nombre;
                                    selectedArticleId.value = article.id;
                                    suggestionsList.style.display = 'none';
                                    submitBtn.disabled = false;
                                });
                                suggestionsList.appendChild(item);
                            });
                            suggestionsList.style.display = 'block';
                        } else {
                            suggestionsList.innerHTML = '<div class="list-group-item text-muted">No se encontraron insumos</div>';
                            suggestionsList.style.display = 'block';
                        }
                    });
            }, 300);
        });
        
        document.addEventListener('click', function(e) {
            if (!articleSearch.contains(e.target) && !suggestionsList.contains(e.target)) {
                suggestionsList.style.display = 'none';
            }
        });
    }
    
    // Remove ingredient handler
    document.querySelectorAll('.remove-ingredient').forEach(btn => {
        btn.addEventListener('click', function() {
            const insumoId = this.dataset.insumoId;
            const productoId = this.dataset.productoId;
            
            if (confirm('¿Eliminar este insumo de la receta?')) {
                const formData = new FormData();
                formData.append('id_insumo', insumoId);
                formData.append('id_producto', productoId);
                
                fetch('{{ url_for("productos.delete_insumo") }}', {
                    method: 'POST',
                    body: formData
                })
                    .then(response => response.json())
                    .then(data => {
			if (data.success) {
                            location.reload();
			}
                    });
            }
        });
    });
    
});



async function deleteInsumo(button){
    if (!confirm('¿Seguro que quieres borrar este insumo?')) return;
    let url = button.getAttribute('url');
    let li = button.closest('li')
    let id_insumo = li.getAttribute('id_insumo');
    let id_producto = li.getAttribute('id_producto');
    let data = {
        'id_insumo': parseInt(id_insumo),
        'id_producto': parseInt(id_producto)
    }

    let response = await CCT.Request.fetch({url: url, data : data, type: 'POST'})
    CCT.HTML.writeOn({html: response.html, url:response.url})
}

async function displayOptions(input){
    let suggestions = document.getElementById('suggestions');
    if (input.value === "") {
        suggestions.style.display = 'none';
        return;
    }
    let list = document.getElementById('suggestions-list');
    let url = input.getAttribute('url')
    let articles = await CCT.Request.fetch({url: url + input.value})

    suggestions.style.display = 'block';
    CCT.HTML.cleanInnerHTML(list);

    for (let p of articles) {
        let attribs = { 'value': p.id }
        let selectItem = function () {
            list.innerHTML = "";
            input.value = p.nombre + " (" + p.unidad + ")";
            suggestions.style.display = 'none';
            document.getElementById('id_articulo').value = p.id
        }
        let li = CCT.HTML.createElement('li', attribs, p.nombre, 'click', selectItem);
        list.appendChild(li);
    }
}



window.onload = function () {
    let product = document.getElementById('product');
    let id_product = product.getAttribute('productID');

    let add_button = document.getElementById('add-art');
    add_button.addEventListener('click', function(){
        showForm(this)
    });

    let del_buts = document.getElementsByName('remove-art');
    for (let b of del_buts){
        b.addEventListener('click', function (){
            deleteInsumo(this);
        })
    }

    let art_input = document.getElementById('article')
    art_input.addEventListener('input', function(){
        displayOptions(this)
    })


    document.getElementById('cancel').addEventListener('click', function(){
        CCT.Event.changeVisibility('overlay')
    })
}
