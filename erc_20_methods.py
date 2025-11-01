from web3 import Web3

ERC20_ABI = ERC20_ABI = [
    {
        "constant": True,
        "inputs": [],
        "name": "name",
        "outputs": [
            {
                "name": "",
                "type": "string"
            }
        ],
        "payable": False,
        "stateMutability": "view",
        "type": "function"
    },
    {
        "constant": False,
        "inputs": [
            {
                "name": "_spender",
                "type": "address"
            },
            {
                "name": "_value",
                "type": "uint256"
            }
        ],
        "name": "approve",
        "outputs": [
            {
                "name": "",
                "type": "bool"
            }
        ],
        "payable": False,
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "constant": True,
        "inputs": [],
        "name": "totalSupply",
        "outputs": [
            {
                "name": "",
                "type": "uint256"
            }
        ],
        "payable": False,
        "stateMutability": "view",
        "type": "function"
    },
    {
        "constant": False,
        "inputs": [
            {
                "name": "_from",
                "type": "address"
            },
            {
                "name": "_to",
                "type": "address"
            },
            {
                "name": "_value",
                "type": "uint256"
            }
        ],
        "name": "transferFrom",
        "outputs": [
            {
                "name": "",
                "type": "bool"
            }
        ],
        "payable": False,
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "constant": True,
        "inputs": [],
        "name": "decimals",
        "outputs": [
            {
                "name": "",
                "type": "uint8"
            }
        ],
        "payable": False,
        "stateMutability": "view",
        "type": "function"
    },
    {
        "constant": True,
        "inputs": [
            {
                "name": "_owner",
                "type": "address"
            }
        ],
        "name": "balanceOf",
        "outputs": [
            {
                "name": "balance",
                "type": "uint256"
            }
        ],
        "payable": False,
        "stateMutability": "view",
        "type": "function"
    },
    {
        "constant": True,
        "inputs": [],
        "name": "symbol",
        "outputs": [
            {
                "name": "",
                "type": "string"
            }
        ],
        "payable": False,
        "stateMutability": "view",
        "type": "function"
    },
    {
        "constant": False,
        "inputs": [
            {
                "name": "_to",
                "type": "address"
            },
            {
                "name": "_value",
                "type": "uint256"
            }
        ],
        "name": "transfer",
        "outputs": [
            {
                "name": "",
                "type": "bool"
            }
        ],
        "payable": False,
        "stateMutability": "nonpayable",
        "type": "function"
    },
    {
        "constant": True,
        "inputs": [
            {
                "name": "_owner",
                "type": "address"
            },
            {
                "name": "_spender",
                "type": "address"
            }
        ],
        "name": "allowance",
        "outputs": [
            {
                "name": "",
                "type": "uint256"
            }
        ],
        "payable": False,
        "stateMutability": "view",
        "type": "function"
    },
    {
        "payable": True,
        "stateMutability": "payable",
        "type": "fallback"
    },
    {
        "anonymous": False,
        "inputs": [
            {
                "indexed": True,
                "name": "owner",
                "type": "address"
            },
            {
                "indexed": True,
                "name": "spender",
                "type": "address"
            },
            {
                "indexed": False,
                "name": "value",
                "type": "uint256"
            }
        ],
        "name": "Approval",
        "type": "event"
    },
    {
        "anonymous": False,
        "inputs": [
            {
                "indexed": True,
                "name": "from",
                "type": "address"
            },
            {
                "indexed": True,
                "name": "to",
                "type": "address"
            },
            {
                "indexed": False,
                "name": "value",
                "type": "uint256"
            }
        ],
        "name": "Transfer",
        "type": "event"
    }
]

class ERC20:
    
    erc20_abi = ERC20_ABI
    
    def __init__(self, web3: Web3, private_key: str, token_address: str):
        self.web3 = web3
        self.private_key = private_key
        self.address = Web3.to_checksum_address(self.web3.eth.account.from_key(private_key = self.private_key).address)
        self.token_address = Web3.to_checksum_address(token_address)
        self.token_contract = self.web3.eth.contract(address = self.token_address, abi = ERC20.erc20_abi)
        
    def get_decimals(self) -> int:
        return int(self.token_contract.functions.decimals().call())

    def get_balance(self, address = None) -> int | float:
        if not address:
            address = self.address
        return self.token_contract.functions.balanceOf(address).call() / (10 ** self.get_decimals())
    
    def get_symbol(self) -> str:
        return self.token_contract.functions.symbol().call()
    
    def get_allowance(self, spender, owner = None) -> int | float:
        if not owner:
            owner = self.address        
        return self.token_contract.functions.allowance(owner, spender).call() / (10 ** self.get_decimals())
    
    def get_total_supply(self) -> int:
        return int(self.token_contract.functions.totalSupply().call())
    
    def get_name(self) -> str:
        return self.token_contract.functions.name().call()
    
    def approve(self, spender, value):
        tx_params = {'from': self.address, 'nonce': self.web3.eth.get_transaction_count(self.address), 'gasPrice': self.web3.eth.gas_price, 'gas': 100000}
        transaction = self.token_contract.functions.approve(spender, value).build_transaction(tx_params)
        tx_params['gas'] = int(self.web3.eth.estimate_gas(transaction) * 1.2)
        
        sign_tx = self.web3.eth.account.sign_transaction(transaction, self.private_key)
        tx_hash = self.web3.eth.send_raw_transaction(sign_tx.raw_transaction)
        
        return tx_hash
    
    def transfer(self, to, value):
        tx_params = {'from': self.address, 'nonce': self.web3.eth.get_transaction_count(self.address), 'gasPrice': self.web3.eth.gas_price}
        transaction = self.token_contract.functions.transfer(Web3.to_checksum_address(to), value).build_transaction(tx_params)
        tx_params['gas'] = int(self.web3.eth.estimate_gas(transaction) * 1.2)
        
        sign_tx = self.web3.eth.account.sign_transaction(transaction, self.private_key)
        tx_hash = self.web3.eth.send_raw_transaction(sign_tx.raw_transaction)
        
        return tx_hash
    
    